"""Custom fields the case studies archive reads (values from the design). Adds what is missing, never overwrites."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import xrpc  # noqa: E402
K = ('client', 'tag', 'category', 'from', 'stat', 'stat_label', 'stat_note')
BILL, AR = 'Billing & collections', 'A/R recovery'
D = {412946: ('Corona Heights Surgery Center', 'Revenue cycle', BILL, '$9K', '~$500K', 'Monthly collections', '19 days in A/R'),
     411939: ('Golden State Heart & Vascular', 'A/R recovery', AR, '', '$1.8M+', 'Aged A/R recovered, Aug 2025 – Jul 2026', ''),
     409631: ('Sophus · AI coder', 'AI coding', 'AI coding', '', '5x', 'Coding throughput', '95% accuracy'),
     401724: ('DT Nephrology', 'Medical billing', BILL, '', '$28K', 'Monthly collections', ''),
     399624: ('EHP LLC', 'Home health billing', BILL, '$5K', '$50K', 'Monthly collections', '95% collection ratio'),
     397967: ('ID Labs', 'Credentialing', 'Credentialing', '', '$347K', 'Lost revenue recovered', ''),
     397313: ('C&CCC', 'Revenue cycle', BILL, '$160K', '$1.5M+', 'Monthly collections', 'A/R days cut to 32'),
     395072: ('GLML', 'A/R recovery', AR, '', '56%', 'Revenue growth', '76% aged A/R recovery'),
     392587: ('SWCA', 'Collections', BILL, '', '35%', 'Higher monthly collections', ''),
     390984: ('Oceana Gastroenterology', 'Denial management', 'Denial management', '', '30%', 'More, from 2,000 denied claims', ''),
     390352: ('CCL', 'Medical billing', BILL, '', '91%', 'First-pass rate', '30% A/R reduction')}
X = {412946: {'period': '12 months', 'stat_2': '99.47%', 'stat_2_label': 'Clean claim ratio', 'stat_3': '19', 'stat_3_label': 'Days in A/R',
              'summary': 'Starting with just 11 claims, MedCare MSO built a complete revenue cycle from the ground up, reaching a 99.47% clean claim ratio and 19 days in A/R within one year.'},
     411939: {'summary': 'How a focused 30+ day A/R recovery and denial management strategy recovered $1.8M+ in aged receivables.'}}
FEATURED = {411939: 412014}  # Golden State has neither thumbnail nor featured image; this is the photo the design shows for it
for pid, vals in D.items():
    want = {'case_study_' + k: v for k, v in {**dict(zip(K, vals)), **X.get(pid, {})}.items() if v}
    post = xrpc.call('wp.getPost', str(pid), ['custom_fields', 'post_thumbnail'])
    have = {c['key'] for c in post['custom_fields']}
    edit = {'custom_fields': [{'key': k, 'value': v} for k, v in want.items() if k not in have]}
    if pid in FEATURED and not post.get('post_thumbnail'):
        edit['post_thumbnail'] = FEATURED[pid]
    if edit['custom_fields'] or len(edit) > 1:
        try:
            xrpc.call('wp.editPost', str(pid), edit)
        except RuntimeError as e:  # some posts print a <style> before the XML reply; the check below tells whether it saved
            print('reply not readable:', str(e)[:40])
    now = {c['key']: c['value'] for c in xrpc.call('wp.getPost', str(pid), ['custom_fields'])['custom_fields']}
    print(pid, len(edit['custom_fields']), 'added', 'ok' if all(now.get(k) == v for k, v in want.items()) else {k: now.get(k) for k in want if now.get(k) != want[k]})
