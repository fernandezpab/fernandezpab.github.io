(function () {
  let observer;
  function revealSections() {
    if (observer) observer.disconnect();
    if (!('IntersectionObserver' in window) || !window.matchMedia || !Element.prototype.animate) return;
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    if (reduced.matches) return;
    const selector = 'main .intro-grid > *, main .section-head, main .fields h2, main .area, main .paper, main .card, main .timeline article, main .course-list li, main .contact-section, main .content h2';
    const elements = Array.from(document.querySelectorAll(selector));
    const edge = window.innerHeight;
    observer = new IntersectionObserver((entries, source) => {
      let sequence = 0;
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        const node = entry.target;
        source.unobserve(node);
        if (reduced.matches || node.contains(document.activeElement) || entry.boundingClientRect.top < 0) continue;
        const animation = node.animate([
          { opacity: 0, transform: 'translateY(15px)' },
          { opacity: 1, transform: 'translateY(0)' }
        ], { duration: 520, delay: Math.min(sequence++, 2) * 65,
             easing: 'cubic-bezier(.2,.65,.3,1)', fill: 'backwards' });
        const finish = () => animation.cancel();
        node.addEventListener('focusin', finish, {once:true});
        animation.onfinish = animation.oncancel = () => node.removeEventListener('focusin', finish);
      }
    }, { rootMargin: '0px', threshold: 0 });
    for (const node of elements) {
      if (node.getBoundingClientRect().top >= edge) observer.observe(node);
    }
  }
  revealSections();
  window.addEventListener('grafito:render', revealSections);
})();
