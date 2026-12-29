(() => {
  function mount() {
    const browser = document.querySelector('.pkg-browser')
    if (!browser || browser.dataset.ready) return
    browser.dataset.ready = 'true'
    const search = browser.querySelector('input')
    const buttons = [...browser.querySelectorAll('[data-filter]')]
    const status = browser.querySelector('[role=status]')
    const groups = [...browser.querySelectorAll('section')]
    const reset = browser.querySelector('[data-reset]')
    const comparison = document.querySelector(".pkg-comparison")
    let filter = 'All'

    function update() {
      const query = search.value.toLowerCase().trim()
      let count = 0
      for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.filter === filter))
      for (const group of groups) {
        let visible = 0
        for (const item of group.querySelectorAll('article')) {
          const matches = filter === 'All' || item.dataset.tags.split(' ').includes(filter)
          item.hidden = !(matches && (item.textContent + ' ' + group.querySelector('h2').textContent).toLowerCase().includes(query))
          if (!item.hidden) visible++
        }
        group.hidden = !visible
        count += visible
      }
      status.textContent = count ? count + (count === 1 ? ' entry' : ' entries') :
        filter === 'Nim' ? 'No Nim packages are listed yet.' : 'No matches. Try another name or filter.'
      reset.hidden = filter === 'All' && !search.value
      if (comparison) comparison.hidden = Boolean(query) || !["All", "SDK"].includes(filter)
    }
    for (const button of buttons) button.addEventListener('click', () => {
      filter = button.dataset.filter
      update()
    })
    reset.addEventListener('click', () => {
      search.value = ''
      filter = 'All'
      update()
      search.focus()
    })
    search.addEventListener('input', update)
    browser.querySelector('.pkg-controls').hidden = false
    update()
  }
  if (window.document$) window.document$.subscribe(mount)
  else mount()
})()
