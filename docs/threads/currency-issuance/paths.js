// Keep the entire transcript readable without JavaScript.
const picker = document.querySelector('#topic');
const items = [...document.querySelectorAll('#conversation > li')];

function showPath() {
  const ids = picker.value.split(' ');
  const visible = [];
  for (const item of items) {
    const post = item.querySelector('article');
    item.hidden = !!picker.value && !ids.includes(post.id.slice(5));
    if (!item.hidden) visible.push(post);
  }
  document.querySelector('#count').textContent = visible.length + ' posts';
  document.querySelector('#last').href = '#' + visible[visible.length - 1].id;
}

// A reply or quote may belong to a different branch.
function followPost() {
  const post = document.getElementById(location.hash.slice(1));
  if (post?.closest('li[hidden]')) {
    picker.value = '';
    showPath();
    post.scrollIntoView();
  }
}

picker.addEventListener('change', () => {
  if (location.hash) history.replaceState(null, '', location.pathname + location.search);
  showPath();
});
window.addEventListener('hashchange', followPost);
document.querySelector('#paths').hidden = false;
showPath();
followPost();

// Expand the author's notes without losing the current reading path.
const notes = [...document.querySelectorAll('details.commentary')];
const toggleNotes = document.querySelector('#toggle-notes');
function updateNotesButton() {
  toggleNotes.textContent = notes.every(note => note.open) ? 'Collapse all notes' : 'Expand all notes';
}
toggleNotes.addEventListener('click', () => {
  const expand = notes.some(note => !note.open);
  for (const note of notes) note.open = expand;
});
for (const note of notes) note.addEventListener('toggle', updateNotesButton);
updateNotesButton();
toggleNotes.hidden = false;
