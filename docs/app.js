(() => {
  const filters = document.querySelectorAll('[data-filter]');
  const projects = document.querySelectorAll('[data-category]');
  filters.forEach(button => button.addEventListener('click', () => {
    const category = button.dataset.filter;
    filters.forEach(item => { const active = item === button; item.classList.toggle('active', active); item.setAttribute('aria-pressed', String(active)); });
    let visible = 0;
    projects.forEach(project => {
      const match = category === 'All' || (category === 'Studies' ? project.closest('.studies-grid') : project.dataset.category === category);
      project.hidden = !match;
      if (!project.hidden) visible++;
    });
    document.querySelectorAll('.project-grid').forEach(grid => grid.classList.toggle('filtered', category !== 'All'));
    document.querySelector('#filter-status').textContent = `${visible} ${visible === 1 ? 'project' : 'projects'} shown`;
    document.querySelector('.selected-empty').hidden = !!document.querySelector('.selected-grid .project-item:not([hidden])');
    document.querySelector('.studies-empty').hidden = !!document.querySelector('.studies-grid .project-item:not([hidden])');
  }));
  const reel = document.querySelector('.reel');
  if (reel) {
    const frames = [...reel.querySelectorAll('.frame')];
    const thumbs = [...reel.querySelectorAll('.thumb')];
    const strip = reel.querySelector('.strip');
    const stage = reel.querySelector('.stage');
    const track = reel.querySelector('.frames');
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const number = n => String(n).padStart(2, '0');
    let current = 0;

    // Only move the strip, never the page, when changing frames.
    function alignStrip(smooth) {
      const thumb = thumbs[current];
      strip.scrollTo({
        left: thumb.offsetLeft + (thumb.offsetWidth - strip.clientWidth) / 2,
        behavior: smooth && !reduced.matches ? 'smooth' : 'instant'
      });
    }

    function show(index, smooth = true) {
      const total = frames.length;
      current = (index + total) % total;
      const moveFocus = frames.includes(document.activeElement);
      reel.classList.toggle('instant', !smooth);
      frames.forEach((frame, i) => {
        const offset = (i - current + total) % total;
        const active = offset === 0;
        frame.dataset.position = active ? 'center' : offset === 1 ? 'next'
          : offset === total - 1 ? 'prev' : offset > total / 2 ? 'left' : 'right';
        if (active) frame.removeAttribute('aria-hidden');
        frame.tabIndex = active ? 0 : -1;
        thumbs[i].setAttribute('aria-pressed', String(active));
      });
      if (moveFocus) frames[current].focus({preventScroll:true});
      frames.forEach((frame,i) => { if (i !== current) frame.setAttribute('aria-hidden','true'); });
      const title = frames[current].querySelector('h2').textContent;
      reel.querySelector('.counter b').textContent = number(current + 1);
      reel.querySelector('#current-frame').textContent = title + ', ' + (current + 1) + ' of ' + total;
      alignStrip(smooth);
    }

    reel.querySelector('.next').onclick = e => show(current + 1, !!e.detail);
    reel.querySelector('.previous').onclick = e => show(current - 1, !!e.detail);
    thumbs.forEach((thumb,i) => thumb.onclick = e => show(i, !!e.detail));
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
      show(current + (e.key === 'ArrowLeft' ? -1 : 1), false);
      if (thumbs.includes(e.target)) thumbs[current].focus({preventScroll:true});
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
        if (!reduced.matches) track.style.transform = 'translateX(' + Math.tanh(dx / 230) * 150 + 'px)';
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
          show(current - Math.sign(dx));
        }
      }
      ['pointerup','pointercancel','lostpointercapture'].forEach(event => area.addEventListener(event,release));
      area.addEventListener('click', e => {
        if (moved && e.detail) { e.preventDefault(); e.stopPropagation(); moved = false; }
      }, true);
    }
    swipe(stage);
    swipe(strip);
    window.addEventListener('resize', () => alignStrip(false));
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
