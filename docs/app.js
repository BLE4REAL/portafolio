(() => {
  const reel = document.querySelector('.reel');
  if (reel) {
    const frames = [...reel.querySelectorAll('.frame')];
    const galleries = frames.map((_, i) => [...reel.querySelectorAll('[data-project="' + i + '"]')]);
    let thumbs = galleries[0], view = 0;
    const strip = reel.querySelector('.strip');
    const stage = reel.querySelector('.stage');
    const track = reel.querySelector('.frames');
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    let current = 0;
    // With two projects, the previous and next previews share one cover.
    const preview = frames.length === 2 ? document.createElement('div') : null;
    if (preview) {
      preview.className = 'frame';
      preview.dataset.position = 'prev';
      preview.setAttribute('aria-hidden', 'true');
      preview.onclick = () => show(1 - current);
      track.append(preview);
    }

    const movie = reel.querySelector('video');
    const playback = reel.querySelector('.playback');
    const caption = reel.querySelector('.caption h2');
    function updatePlayback() {
      playback.setAttribute('aria-label', movie.paused ? 'Play animation' : 'Pause animation');
    }
    if (movie) {
      movie.onpause = movie.onplay = updatePlayback;
      playback.onclick = () => movie.paused ? movie.play().catch(updatePlayback) : movie.pause();
    }

    function selectView(index) {
      view = (index + thumbs.length) % thumbs.length;
      thumbs.forEach((button,i) => button.setAttribute('aria-pressed', String(i === view)));
      const image = frames[current].querySelector('img');
      image.src = thumbs[view].querySelector('img').src;
      image.alt = thumbs[view].getAttribute('aria-label').slice(5);
      reel.querySelector('#current-frame').textContent = frames[current].dataset.title + ', ' + image.alt + ', ' + (view + 1) + ' of ' + thumbs.length;
      const animated = thumbs[view].hasAttribute('data-movie');
      caption.textContent = frames[current].dataset.title;
      stage.classList.toggle('portrait', animated);
      playback.hidden = !animated;
      if (movie) {
        movie.hidden = !animated;
        movie.pause();
        if (animated) {
          movie.currentTime = 0;
          updatePlayback();
          if (!reduced.matches) movie.play().catch(updatePlayback);
        }
      }
    }

    function show(index, smooth = true) {
      const total = frames.length;
      const cover = thumbs[0];
      const outgoing = frames[current].querySelector('img');
      outgoing.src = cover.querySelector('img').src;
      outgoing.alt = cover.getAttribute('aria-label').slice(5);

      current = (index + total) % total;
      reel.classList.toggle('instant', !smooth);
      frames.forEach((frame, i) => {
        const offset = (i - current + total) % total;
        const active = offset === 0;
        frame.dataset.position = active ? 'center' : offset === 1 ? 'next'
          : offset === total - 1 ? 'prev' : offset > total / 2 ? 'left' : 'right';
        if (active) frame.removeAttribute('aria-hidden');

      });
      if (preview) preview.replaceChildren(galleries[1 - current].at(-1).querySelector('img').cloneNode());
      frames.forEach((frame,i) => { if (i !== current) frame.setAttribute('aria-hidden','true'); });
      thumbs = galleries[current];
      strip.replaceChildren(...thumbs);
      thumbs.forEach(button => button.hidden = false);
      const progress = reel.querySelector('.reel-bar');
      progress.setAttribute('aria-valuenow', current + 1);
      progress.style.setProperty('--progress', (current + 1) / total);
      selectView(0, false);
    }

    reel.querySelector('.next').onclick = e => show(current + 1, !!e.detail);
    reel.querySelector('.previous').onclick = e => show(current - 1, !!e.detail);
    galleries.forEach(group => group.forEach((thumb,i) => thumb.onclick = e => selectView(i, !!e.detail)));
    frames.forEach((frame,i) => frame.addEventListener('click', e => {
      if (i === current) return;
      e.preventDefault();
      show(i);
    }));
    document.addEventListener('keydown', e => {
      if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.defaultPrevented) return;
      if (!reel.contains(e.target) && (e.target !== document.body || stage.getBoundingClientRect().bottom < 0)) return;
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      const delta = e.key === 'ArrowLeft' ? -1 : 1;
      if (thumbs.includes(e.target)) {
        selectView(view + delta, false);
        thumbs[view].focus({preventScroll:true});
      } else show(current + delta, false);
    });

    // Wait for horizontal intent so taps follow links and vertical swipes still scroll.
    function swipe(area) {
      let start, moved = false;
      area.addEventListener('pointerdown', e => {
        if (!e.isPrimary || e.button !== 0 || e.target.closest('.step')) return;
        moved = false;
        start = {x:e.clientX, y:e.clientY, time:e.timeStamp, id:e.pointerId};
      });
      area.addEventListener('pointermove', e => {
        if (start?.id !== e.pointerId) return;
        const dx = e.clientX - start.x;
        if (!moved) {
          if (Math.abs(e.clientY - start.y) > Math.abs(dx) + 5) { start = null; return; }
          if (Math.abs(dx) < 7) return;
          moved = true;
          area.setPointerCapture(e.pointerId);
          reel.classList.remove('instant');
          track.classList.add('dragging');
        }
        if (area === stage && !reduced.matches) track.style.transform = 'translateX(' + Math.tanh(dx / 230) * 150 + 'px)';
      });
      function release(e) {
        // Capturing on the parent releases implicit touch capture on its child.
        if (e.type === 'lostpointercapture' && e.target !== area) return;
        if (start?.id !== e.pointerId) return;
        const dx = e.clientX - start.x;
        const speed = Math.abs(dx) / Math.max(e.timeStamp - start.time, 1);
        start = null;
        track.classList.remove('dragging');
        track.style.transform = '';
        if (moved && e.type === 'pointerup' && (Math.abs(dx) > 44 || (Math.abs(dx) > 14 && speed > .35))) {
          if (area === strip) selectView(view - Math.sign(dx));
          else show(current - Math.sign(dx));
        }
      }
      ['pointerup','pointercancel','lostpointercapture'].forEach(event => area.addEventListener(event,release));
      area.addEventListener('click', e => {
        if (moved && e.detail) { e.preventDefault(); e.stopPropagation(); moved = false; }
      }, true);
    }
    swipe(stage);
    swipe(strip);
    show(0, false);
  }
  const dialog = document.querySelector('.lightbox');
  let imageTrigger;
  document.querySelectorAll('.artwork-open').forEach(button => button.addEventListener('click', () => {
    if (!dialog || !dialog.showModal) { window.location.href = button.dataset.image; return; }
    imageTrigger = button;
    const img = dialog.querySelector('img'); img.src = button.dataset.image; img.alt = button.dataset.caption;
    dialog.querySelector('p').textContent = button.dataset.caption;
    dialog.showModal();
  }));
  dialog?.querySelector('.close-lightbox').addEventListener('click', () => dialog.close());
  dialog?.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
  dialog?.addEventListener('close', () => imageTrigger?.focus());
  document.querySelectorAll('model-viewer').forEach(viewer => {
    const progress = viewer.querySelector('.model-progress');
    progress.hidden = true;
    viewer.querySelector('.model-poster').addEventListener('click', async () => {
      progress.hidden = false;
      await customElements.whenDefined('model-viewer');
      viewer.dismissPoster();
    });
    viewer.addEventListener('progress', event => { progress.hidden = event.detail.totalProgress >= 1; });
    viewer.addEventListener('error', () => { const error = viewer.parentElement.querySelector('.model-error'); error.hidden = false; });
    viewer.addEventListener('load', () => { const error = viewer.parentElement.querySelector('.model-error'); error.hidden = true; });
  });
})();
