// A bare ?light (or &light after a place) wins over older theme links.
export const isNight=query=>!query.has('light')&&query.get('theme')!=='day'
