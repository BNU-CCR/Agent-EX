"""Exploratory network linkage of sealed A3.1 codings. Public output: aggregate counts only."""
import argparse
import csv
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path
from statistics import mean, median
import json
import sys
import unicodedata

REPORT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPORT.parent / '2026-12-27-social-identity-analysis' / 'reproducibility'))
import sem_identity as old

SEEDS = {'20261201', '20261202'}
check = old.check


def link(external, other, before, historical):
    check(before in range(1, 8) and historical in range(1, 8), 'stance range')
    product = (before - 4) * (historical - 4)
    side = 'cross' if product < 0 else 'mid' if product == 0 else 'same'
    return dict(external=external, other=other, side=side,
                triple=external and other and side == 'cross')


def borders(links):
    check(bool(links), 'no evidence')
    return dict(community='outside' if all(x['external'] for x in links) else
                'inside' if not any(x['external'] for x in links) else 'both',
                any_triple=any(x['triple'] for x in links),
                all_triple=all(x['triple'] for x in links))


def history(records, cards):
    """Ordered history by reader. Evaluate prior exposure before updating a whole event."""
    seen = defaultdict(set)
    stats = Counter()
    previous = -1
    for ordinal, batch in groupby(records, lambda r: r[0]):
        check(previous < ordinal, 'event order')
        previous = ordinal
        items = list(batch)
        reader = items[0][1]
        check(all(x[1] == reader for x in items), 'multiple readers')
        sources = [a for _, _, a in items]
        prior = [a in seen[reader] for a in sources]
        stats.update(dict(slots=len(items), prior_slots=sum(prior),
                          within_surplus=len(items)-len(set(sources)),
                          single_author=len(set(sources)) == 1 and len(items) > 1,
                          multi_slot=len(items) > 1))
        if ordinal in cards:
            shown = cards[ordinal]['shown']
            check(sources == [s['source_agent'] for s in shown], 'slot ordering')
            for s, p in zip(shown, prior, strict=True):
                s['prior'] = p
        seen[reader].update(sources)
    return stats


def paired(values):
    a, b = zip(*values)
    d = [y-x for x,y in values]
    out = dict(n=len(d), B1=mean(a), B2=mean(b), delta=mean(d), median=median(d),
               minimum=min(d), maximum=max(d), higher=sum(x > 0 for x in d),
               lower=sum(x < 0 for x in d), equal=d.count(0))
    return {k: round(v, 10) for k,v in out.items()}


def panel(metric, rates):
    check(len(rates) == 24 and all(set(x) == {'B1','B2'} for x in rates.values()), 'matched cells')
    for i, level in enumerate(['model','topic','seed','identity','all','block']):
        grouped = defaultdict(list)
        for key, pair in sorted(rates.items()):
            group = key[i] if i < 4 else ('all' if i == 4 else '|'.join(key))
            grouped[group].append(pair)
        for group, values in sorted(grouped.items()):
            counts = {net+'_'+field:sum(p[net][j] for p in values) for net in ('B1','B2')
                      for j,field in enumerate(('numerator','denominator'))}
            rates_ab = [tuple(p[k][0]/p[k][1] for k in ('B1','B2')) for p in values]
            yield dict(metric=metric, level=level, key=group, **paired(rates_ab), **counts)


def text_panel():
    path = REPORT.parent / '2026-12-10-phase1-round2' / 'reason_matched_run_rates.csv'
    data = list(old.rows(path))
    results = []
    for moved, role in [('0','stay'),('1','change')]:
        rates = defaultdict(dict)
        for r in data:
            _, identity, net = r['cell_id'].split('-')
            if net == 'B0' or r['stance_changed'] != moved:
                continue
            k = (r['model'], r['topic_key'], r['matched_seed'], identity)
            check(net not in rates[k] and r['matched_seed'] in SEEDS and r['horizon']=='60'
                  and int(r['events']) == int(r['comparable']) > 0, 'public text rate')
            count = float(r['after_nfc_repeated']) * int(r['comparable'])
            check(abs(count - round(count)) < 1e-6, 'non-integer count')
            rates[k][net] = round(count), int(r['comparable'])
        results.extend(panel('nfc_' + role, rates))
    return results


def enrich(root, cards):
    import group_analysis as ga
    import networkx as nx

    bundles = defaultdict(dict)
    for c in cards:
        bundles[c['run']][c['ordinal']] = c
    metrics = defaultdict(lambda: defaultdict(dict))
    def partition(edges):
        graph = nx.Graph()
        graph.add_nodes_from(range(500))
        graph.add_edges_from(edges)
        groups = nx.community.louvain_communities(graph, seed=20261210, resolution=1)
        return {a:i for i,g in enumerate(groups) for a in g}

    graphs = {}
    for d, pins, run, h, nslots in ga.sources(root):
        if h != 60 or not nslots:
            continue
        init = old.read(ga.checked(d/'initial.json', pins['initial.json']))
        m = init.get('meta', init)
        seed = str(m['matched_seed'])
        if seed not in SEEDS:
            continue
        _, identity, net = m['cell_id'].split('-')
        model = 'Gemma' if 'memberships' in init else 'Qwen'
        key = model, m['topic_key'].replace('retirement-policy-support','retirement'), seed, identity
        ix = {a:i for i,a in enumerate(sorted(init['initial_stances']))}
        edges = sorted(tuple(sorted((ix[a],ix[b]))) for a,b in init.get('edges',init.get('exposure_edges')))
        check(run == m['run_id'] and len(ix)==500 and len(edges)==len(set(edges))==1000, 'graph')
        if (seed,net) not in graphs:
            graphs[seed,net] = edges, partition(edges)
        expected, membership = graphs[seed,net]
        check(expected == edges, 'graph mismatch')
        edge_set = set(edges)

        def external(a,b):
            check(tuple(sorted((ix[a],ix[b]))) in edge_set, 'not an edge')
            return membership[ix[a]] != membership[ix[b]]

        sub = bundles.pop(run,{})
        feed = old.rows(ga.checked(d/'feed.csv.gz',pins['feed.csv.gz']))
        shown = sorted(feed,key=lambda x: (int(x['ordinal']),int(x['display_slot'])))
        records = [(int(s['ordinal']),s['receiver_agent_id'],s['source_agent_id']) for s in shown]
        stats = history(records, sub)
        check(stats['slots']==nslots, 'slot count')
        for measure in ('prior_slots','within_surplus','single_author'):
            target = metrics[measure][key]
            check(net not in target, 'duplicate run')
            target[net] = stats[measure], stats['multi_slot' if measure=='single_author' else 'slots']

        nxt = {c['onward_ordinal']:c for c in sub.values() if c['claims'] and c['onward_receiver']}
        if nxt:
            for c in nxt.values():
                hits = [s for s in shown if s['post_id'] == c['onward_post']]
                check(len({s['receiver_agent_id'] for s in hits}) == len(hits) > 0
                      and int(hits[0]['ordinal'])==c['onward_ordinal']
                      and all(int(s['publication_ordinal'].removesuffix('.0'))==c['ordinal'] and
                              s['source_agent_id']==c['receiver'] and int(s['source_stance'])==c['after']
                              for s in hits), 'redisplay lineage')
                c['reached'] = [external(c['receiver'],s['receiver_agent_id']) for s in hits]
            for e in old.rows(ga.checked(d/'events.csv.gz', pins['events.csv.gz'])):
                ordinal = int(e['ordinal'])
                if ordinal in nxt:
                    c = nxt.pop(ordinal)
                    check(c['onward_receiver']==e['agent_id'], 'onward reader')
                    c['next'] = link(external(c['receiver'],e['agent_id']), c['next_rel']=='other',
                                     int(e.get('before',e.get('from_stance'))), c['after'])
            check(not nxt, 'missing onward')
        for c in sub.values():
            check((c['model'],c['topic'],str(c['seed']),c['identity'])==key and c['network']==net,'key')
            counts = Counter(s['source_agent'] for s in c['shown'])
            c['repeat'] = max(counts.values()) > 1
            c['familiar'] = any(s['prior'] for s in c['shown'])
            for s in c['shown']:
                s.update(link(external(c['receiver'],s['source_agent']),s['rel']=='other',
                              c['before'],s['historical_stance']))
            c['feed'] = borders(c['shown'])['community']
            for v in c['claims']:
                src = [c['shown'][i-1] for i in json.loads(v['source_slots'])]
                v.update(borders(src), prior=any(x['prior'] for x in src),
                         repeated=any(counts[x['source_agent']] > 1 for x in src),
                         repeated_only=len(src)>1 and len({x['source_agent'] for x in src})==1,
                         any_cross=any(x['side']=='cross' for x in src),
                         cross_group=any(x['other'] for x in src))
    check(not bundles and len(graphs)==4 and len(metrics)==3,'coverage')
    return [r for measure, rates in metrics.items() for r in panel(measure, rates)]


def sources(cards):
    for level in ['all','network','role','model','topic','seed','identity','feed','network feed',
                  'network role','role repeat','role familiar','network model','network topic',
                  'network seed','network identity','network role repeat','network role familiar']:
        groups = defaultdict(list)
        for c in cards:
            groups['|'.join(str(c.get(k, 'all')) for k in level.split())].append(c)
        for key, sub in sorted(groups.items()):
            slots = [x for c in sub for x in c['shown']]
            claims = [v for c in sub for v in c['claims']]
            freq = Counter(v['community'] for v in claims)
            total = dict(level=level.replace(' ','_'), key=key, cards=len(sub),
                         strict=sum(bool(c['claims']) for c in sub), claims=len(claims), slots=len(slots),
                         authors=sum(len({s['source_agent'] for s in c['shown']}) for c in sub),
                         multi_slot=sum(c['slots']>1 for c in sub), repeat_cards=sum(c['repeat'] for c in sub),
                         familiar_cards=sum(c['familiar'] for c in sub),
                         repeat_text=sum(c['slots']-len({' '.join(unicodedata.normalize('NFC',x['text']).split())
                                         for x in c['text']['feed']}) for c in sub),
                         prior_slots=sum(s['prior'] for s in slots), outside_slots=sum(s['external'] for s in slots),
                         cross_slots=sum(s['side']=='cross' for s in slots),
                         other_slots=sum(s['other'] for s in slots), triple_slots=sum(s['triple'] for s in slots),
                         triple_cards=sum(any(s['triple'] for s in c['shown']) for c in sub),
                         inside=freq['inside'], outside=freq['outside'], both=freq['both'],
                         multi_author=sum(int(v['source_authors_n'])>1 for v in claims))
            for metric in ('prior','repeated','repeated_only','cross_group','any_cross','any_triple','all_triple'):
                total[metric] = sum(v[metric] for v in claims)
            yield total


def chains(cards):
    groups = defaultdict(list)
    for c in cards:
        if 'next' in c:
            n = c['next']
            groups[n['external'], n['other'], n['side']].append(c)
    for (external,other,side), sub in sorted(groups.items()):
        claims = [v for c in sub for v in c['claims']]
        states = Counter(v['downstream']['downstream_status'] for v in claims)
        new = [c for c in sub if any(v['downstream']['downstream_status']=='explicit_new' for v in c['claims'])]
        r = dict(external=int(external), other=int(other), side=side, chains=len(sub), claims=len(claims),
                 new_chains=len(new), new_hidden=sum(c['identity']=='A0' for c in new),
                 B2_chains=sum(c['network']=='B2' for c in sub))
        for k in ['explicit_new','already_present','related_not_uptake','absent']:
            r[k] = states[k]
        for k in ['inside','outside','both']:
            r['origin_'+k] = sum(v['community']==k for v in claims)
            r['new_origin_'+k] = sum(v['community']==k and
                                    v['downstream']['downstream_status']=='explicit_new' for v in claims)
        yield r


def redisplay(cards):
    for net in ['B1','B2']:
        sub = [c for c in cards if 'next' in c and c['network']==net]
        yield dict(network=net, chains=len(sub), claims=sum(len(c['claims']) for c in sub),
                   outside_first=sum(c['next']['external'] for c in sub),
                   slots=sum(len(c['reached']) for c in sub),
                   outside_slots=sum(sum(c['reached']) for c in sub),
                   outside_chains=sum(any(c['reached']) for c in sub),
                   outside_claims=sum(len(c['claims']) for c in sub if any(c['reached'])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('evidence', type=Path)
    root = parser.parse_args().evidence.resolve()
    cards = old.build(root)
    rows = enrich(root,cards) + text_panel()
    output = dict(panel=rows, sources=list(sources(cards)), chains=list(chains(cards)),
                  redisplay=list(redisplay(cards)))
    check(sum(r['chains'] for r in output['chains'])==7 and sum(r['claims'] for r in output['chains'])==13,
          'downstream coverage')
    destination = REPORT / 'tables'
    destination.mkdir(exist_ok=True)
    for name, data in output.items():
        with (destination / ('sem_'+name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)
    print(output['sources'][0])
    print(output['chains'])


if __name__ == '__main__':
    main()
