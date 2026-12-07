import sys
import json

def link_key(a, b):
  return tuple(sorted((a, b)))


with open(sys.argv[1], 'r') as f:
  data = json.load(f)

capacity = {}
for link in data['links']:
  a, b = link['points']
  capacity[link_key(a, b)] = link['capacity']
used = {key: 0.0 for key in capacity}

circuits = data['possible-circuits']
duration = data['simulation']['duration']
demands = data['simulation']['demands']

allocated = {}
event_number = 0

for t in range(1, duration + 1):
  for i, d in enumerate(demands):
    if d['end-time'] == t and i in allocated:
      event_number += 1
      for key in allocated[i]:
        used[key] -= d['demand']
      del allocated[i]
      print('%d. demand deallocation: %s<->%s st:%d' %
            (event_number, d['end-points'][0], d['end-points'][1], t))

  for i, d in enumerate(demands):
    if d['start-time'] == t:
      event_number += 1
      src, dst = d['end-points']
      chosen = None
      
      for c in circuits:
        if c[0] != src or c[-1] != dst:
          continue
        keys = [link_key(c[k], c[k + 1]) for k in range(len(c) - 1)]
        if all(capacity[key] - used[key] >= d['demand'] - 1e-9 for key in keys):
          chosen = keys
          break

      if chosen is not None:
        for key in chosen:
          used[key] += d['demand']
        allocated[i] = chosen
        result = 'successful'
      else:
        result = 'unsuccessful'

      print('%d. demand allocation: %s<->%s st:%d - %s' %
            (event_number, src, dst, t, result))