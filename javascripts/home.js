// Material can replace the article without reloading the page.
function mountHome() {
  const home = document.querySelector('.pqb-home')
  if (!home || home.dataset.ready) return
  home.dataset.ready = 'true'

  const exchange = home.querySelector('.pqb-exchange')
  const selector = exchange.querySelector('select')
  const format = new Intl.NumberFormat('en-US')
  function showSizes() {
    const {key, ct} = selector.selectedOptions[0].dataset
    exchange.querySelectorAll('.exchange-leg b').forEach((label, i) => {
      label.textContent = format.format(i ? ct : key) + ' bytes'
    })
    exchange.querySelector('.exchange-sum strong').textContent = format.format(+key + +ct) + ' bytes'
  }
  selector.disabled = false
  selector.addEventListener('change', showSizes)
  showSizes()

  const finder = home.querySelector('.pqb-finder')
  const input = finder.querySelector('input')
  const groups = finder.querySelectorAll('details')
  const normalize = text => text.toLowerCase().replace(/[^a-z0-9]+/g, '')
  function filter() {
    const terms = input.value.split(/\s+/).map(normalize).filter(Boolean)
    let total = 0
    for (const group of groups) {
      let count = 0
      for (const row of group.querySelectorAll('.finder-row')) {
        const registry = row.querySelector('small').textContent.split(' ')[0]
        const runtime = { npm: 'JavaScript', PyPI: 'Python', Rust: 'Cargo crates.io' }[registry] || ''
        const text = normalize(row.textContent + ' ' + runtime)
        row.hidden = !terms.every(word => text.includes(word))
        if (!row.hidden) count++
      }
      group.hidden = !count
      group.open = terms.length ? count > 0 : group === groups[0]
      group.querySelector('summary span').textContent = count
      total += count
    }
    finder.querySelector('[role=status]').textContent = !terms.length ? '' : total
      ? total + (total === 1 ? ' match' : ' matches') : 'No matches. Try a package name or clear the filter.'
  }
  input.parentElement.hidden = false
  input.addEventListener('input', filter)
  if (input.value) filter()

  // Four unweighted cycle edges. Calculate the actual cut without running Python.
  const demo = home.querySelector('.cut-demo')
  const nodes = demo.querySelectorAll('.cut-stage button')
  const edges = demo.querySelectorAll('path')
  const reset = demo.querySelector('.cut-readout button')
  const side = [0, 0, 1, 1]
  function score() {
    let cut = 0
    nodes.forEach((node, i) => {
      const group = side[i] ? 'B' : 'A'
      node.textContent = i + ' · ' + group
      node.dataset.side = group
      node.setAttribute('aria-label', node.textContent + ', node ' + i + ' in group ' + group)
      const crosses = side[i] !== side[(i + 1) % nodes.length]
      edges[i].classList.toggle('crosses', crosses)
      if (crosses) cut++
    })
    demo.querySelector('output').textContent = cut + ' of 4 edges · Energy ' + (cut ? '−' + cut : '0')
  }
  nodes.forEach((node, i) => {
    node.disabled = false
    node.addEventListener('click', () => {
      side[i] = 1 - side[i]
      score()
    })
  })
  reset.hidden = false
  reset.addEventListener('click', () => {
    side.splice(0, 4, 0, 0, 1, 1)
    score()
  })
}

if (window.document$) window.document$.subscribe(mountHome)
else mountHome()
