// Without scripting the cover link reveals the poster and transcript via :target.
(() => {
  if (!window.HTMLDialogElement || !HTMLDialogElement.prototype.showModal) return;
  const film = document.getElementById('film');
  const cover = document.querySelector('.watch');
  const poster = film.querySelector('.film-poster');
  const player = film.querySelector('video');
  const status = film.querySelector('.film-status');
  const portrait = matchMedia(poster.querySelector('source').media);
  const notes = film.querySelectorAll('details');
  const dialog = document.createElement('dialog');
  dialog.className = 'cinema';
  dialog.setAttribute('aria-labelledby', 'film-title');
  cover.setAttribute('aria-haspopup', 'dialog');
  document.body.append(dialog);
  dialog.append(film);
  let attempt = 0;
  let slow;

  function show() {
    if (dialog.open) return;
    dialog.showModal();
    dialog.scrollTop = 0;
  }

  function clearStatus() {
    clearTimeout(slow);
    status.replaceChildren();
  }

  function reset() {
    ++attempt;
    clearStatus();
    player.pause();
    player.removeAttribute('src');
    player.load();
    player.hidden = true;
    poster.hidden = false;
  }

  function offerDownload(message, url) {
    const link = document.createElement('a');
    link.textContent = 'Download MP4';
    link.href = url;
    link.download = '';
    status.replaceChildren(message, link);
  }

  function failed() {
    if (!dialog.open || player.hidden) return;
    const url = player.src;
    const reason = player.currentTime > 0 ? 'Playback stopped.' : 'Film didn’t load.';
    const hadFocus = document.activeElement === player;
    reset();
    offerDownload(reason, url);
    const retry = document.createElement('button');
    retry.type = 'button';
    retry.textContent = 'Try again';
    retry.addEventListener('click', play);
    status.insertBefore(retry, status.lastChild);
    if (hadFocus) retry.focus({preventScroll: true});
  }

  function play() {
    if (!dialog.open || !player.hidden) return;
    const ticket = ++attempt;
    const phone = portrait.matches;
    const url = phone ? poster.dataset.phone : poster.href;
    clearStatus();
    player.classList.toggle('portrait', phone);
    player.poster = phone ? poster.querySelector('source').srcset : poster.querySelector('img').src;
    player.src = url;
    player.hidden = false;
    poster.hidden = true;
    player.focus({preventScroll: true});
    slow = setTimeout(() => {
      if (ticket === attempt && player.readyState < 2) offerDownload('Loading the film…', url);
    }, 5000);
    player.play().catch(reason => {
      if (ticket !== attempt || reason.name === 'AbortError') return;
      if (reason.name === 'NotAllowedError') {
        clearStatus();
        status.textContent = 'Press Play in the video controls to start.';
      } else failed();
    });
  }

  function hide() {
    if (!dialog.open) return;
    dialog.close();
    reset();
    notes.forEach(note => { note.open = false; });
    cover.focus({preventScroll: true});
  }

  function dismiss(event) {
    event.preventDefault();
    hide();
    if (history.state?.buiFilm) history.back();
    else history.replaceState(history.state, '', location.href.split('#')[0]);
  }

  function sync() {
    if (location.hash === '#film') show();
    else hide();
  }

  cover.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    history.pushState({buiFilm: true}, '', '#film');
    show();
    play();
  });
  poster.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    play();
  });
  player.addEventListener('error', () => { if (player.error) failed(); });
  player.addEventListener('playing', clearStatus);
  for (const note of notes) {
    const summary = note.querySelector('summary');
    const label = summary.textContent;
    note.addEventListener('toggle', () => {
      if (note.open) {
        player.pause();
        for (const other of notes) if (other !== note) other.open = false;
      }
      summary.textContent = note.open ? 'Back to film' : label;
      dialog.scrollTop = 0;
    });
  }
  const close = film.querySelector('.film-close');
  close.setAttribute('role', 'button');
  close.addEventListener('click', dismiss);
  close.addEventListener('keydown', event => { if (event.key === ' ') dismiss(event); });
  dialog.addEventListener('cancel', dismiss);
  dialog.addEventListener('click', event => { if (event.target === dialog) dismiss(event); });
  window.addEventListener('popstate', sync);
  window.addEventListener('hashchange', sync);
  sync();
})();
