"""Per-post custom fields the library reads (values from the design). Adds what is missing, never overwrites.
white_paper_category, white_paper_stat, white_paper_stat_label (+ _2 / _3 for the featured banner)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import xrpc  # noqa: E402
AI, CO, CD, PA, OP = 'AI in RCM', 'Compliance', 'Coding', 'Prior authorization', 'Practice operations'
D = {412831: (AI, '6.55%', 'Improper Medicare FFS payments', '81%', 'Physicians using AI at work', '63%', 'Leaders leaning toward more RCM automation'),
     403637: (AI, '81.7%', 'Appealed MA denials overturned'),
     401968: (AI, 'AI scribe', 'Less documentation burden'),
     400359: (CD, 'ICD-11', 'Structural changes and training'),
     398880: (CD, '$31.7B', 'Medicare improper payments'),
     397961: (AI, '$19.7B', 'Spent fighting denials each year'),
     397497: (PA, '$68,000', 'Per physician, every year'),
     396453: (CO, 'HIPAA', 'Security risk assessment'),
     394945: (OP, 'Specialty', 'Billing updates and denial prevention'),
     393960: (OP, 'BHI', 'Behavioral health in primary care'),
     392727: (OP, 'RCM', 'Value-based care and payments'),
     390765: (OP, 'PMS', 'Integrated practice management'),
     388800: (OP, 'Denials', 'A prevention playbook'),
     384949: (OP, 'Digital', 'Medical billing, now and next')}
K = ['white_paper_category', 'white_paper_stat', 'white_paper_stat_label', 'white_paper_stat_2', 'white_paper_stat_2_label', 'white_paper_stat_3', 'white_paper_stat_3_label']
for pid, vals in D.items():
    get = lambda: {c['key']: c['value'] for c in xrpc.call('wp.getPost', str(pid), ['custom_fields'])['custom_fields']}
    have = get()
    new = [{'key': k, 'value': v} for k, v in zip(K, vals) if k not in have]
    if new:
        xrpc.call('wp.editPost', str(pid), {'custom_fields': new})
    now = get()
    print(pid, len(new), 'added', all(now.get(k) == v for k, v in zip(K, vals)))
