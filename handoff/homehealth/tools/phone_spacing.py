"""Phone values of this page (up to 767px): spacing, text sizes, centring; the logic is shared, see ../../neurosurgery/tools/phone.py.
`python3 phone_spacing.py live` patches only these values on the live page."""
import os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.append(os.path.join(ROOT, '..', 'neurosurgery', 'tools'))
import phone

CSS = phone.CSS
PANEL = 'padding: 40px 28px 28px 28px;'
SPACING = {
    'Hero - Section': 'padding-top: 56px;', 'Hero - Block 3': 'gap: 32px;', 'Hero - Block': 'margin-top: 28px;',
    'Overview - Section': 'padding-top: 28px;',
    'Challenges - Block 3': 'gap: 28px;', 'Challenges - Block': 'margin-top: 24px;', 'Challenges - List': 'margin: 20px 0px 0px 0px;',
    'Services - Card': 'margin-top: 28px;',
    **{f'Services - {n}': 'margin: 22px 6px 0px 6px;' for n in ('Patient Coverage and Authorization', 'Secure and Streamlined Home Health', 'Coding Excellence', 'Billing and Claims Submission')},
    **{f'Services - Block {n}': 'padding: 22px 22px 22px 22px;' for n in range(9, 13)},
    **{f'Services - {n}': 'padding: 22px 0px 0px 0px;' for n in ('Block', 'Block 4', 'Block 6')},
    'Skills - Card': PANEL, 'Skills - List': 'margin: 28px 0px 0px 0px;',
    'Process - Card': PANEL, 'Process - Steps': 'margin: 28px 0px 0px 0px; gap: 28px;',
    'PDGM - Card': 'margin-top: 28px;',
    'Codes - Card': 'margin-top: 28px;', 'Codes - While a patient is under a home he': 'margin: 22px 0px 0px 0px;',
    'Payers - Block 10': 'gap: 24px; margin-top: 28px;', 'Payers - Block 5': 'gap: 24px;', 'Payers - Block 9': 'gap: 24px;',
    **{f'Payers - Block {n}': 'padding: 24px 0px 0px 0px;' for n in (3, 4, 6, 7, 8)},
    'Denials - Block 8': 'margin-top: 28px;',
    'Audits - Block': 'gap: 14px; margin-top: 28px;', 'Audits - Block 2': 'gap: 14px; margin-top: 14px;', 'Audits - Block 4': 'gap: 14px; margin-top: 14px;',
    'Benefits - Block 2': 'gap: 28px;', 'Benefits - Block 6': 'margin-top: 12px;',
    'Benefits - In-House vs. Outsourced Home Healt': 'margin: 36px 0px 4px 0px;',
    'Why MedCare - Card': 'padding: 24px 24px 32px 24px; gap: 28px;',
    'Why MedCare - Block 9': 'gap: 36px; margin-top: 44px;', 'Why MedCare - Read more client reviews': 'margin: 28px 0px 0px 0px;',
    'Why MedCare - How to Get Started': 'margin: 44px 0px 24px 0px;',
    'Why MedCare - Block 5': 'gap: 0px 10px;', 'Why MedCare - 4 Review You get regular reports': 'padding: 0px 0px 0px 54px;',
    'Case study - Block 15': 'gap: 28px;', 'Case study - Block 16': 'margin-top: 28px;',
    'AI - Image': 'margin-top: 28px;',
    'FAQ - Accordion': 'margin-top: 28px;',
    'Audit - Section': 'padding: 56px 0px 56px 0px;', 'Audit - Card': PANEL + ' gap: 32px;',
}
TITLES = {}
TEXT = {**{f'Why MedCare - {n}': '& b{font-size: 18px; }' for n in ('1 Free audit We review a sample o', '2 Setup You give us access to you', '3 Handover We take over new claim', '4 Review You get regular reports')}, **{f'Why MedCare - {n}': 'font-size: 28px;' for n in ('98.5%', '96%')}, **{f'Why MedCare - {n}': 'font-size: 28px; &::after{width: 20px; height: 20px; }' for n in ('35%', '35% 2')}, **{f'Benefits - {n}': 'font-size: 17px;' for n in ('Staff cover', 'Cost', 'Rule changes', 'Growth', 'Control')}}   # figures of the dark panel ("Up to 35%" was cut at 320px); row titles of the comparison
C, ROW, LINK, QUOTE, LEFT = phone.C, phone.ROW, phone.LINK, phone.QUOTE, 'text-align: left;'
CENTER = {   # see the note in ../../neurosurgery/tools/phone.py; the names are the start of a block's name
    'Hero - Block 2': C, 'Hero - Block': ROW,
    'Overview - List': C,
    'Challenges - Key Challenges Faced': C, 'Challenges - Home health agencies have': C, 'Challenges - Agencies also have': C, 'Challenges - Block': C,
    'Services - Block 14': C, 'Services - List': LEFT,
    'Skills - Block': C,
    'Process - Our Home Health Billing Process': C, 'Process - The home health billing process': C,
    'PDGM - Block 11': C,
    'Codes - While a patient is under': C,
    'Payers - Block 11': C,
    'Denials - Block': C,
    'Audits - Block 5': C,
    'Benefits - Block': C, 'Benefits - Block 6': C, 'Benefits - In-House vs. Outsourced': C,
    'Why MedCare - Why Home Health Agencies': C, 'Why MedCare - MedCare MSO has provided': C, 'Why MedCare - Block 5': C, 'Why MedCare - Results across': C,
    'Why MedCare - Block 7': QUOTE, 'Why MedCare - Block 8': QUOTE, 'Why MedCare - Read more client reviews': C, 'Why MedCare - How to Get Started': C,
    'Case study - Block': C, 'Case study - Block 14': C, 'Case study - Block 16': ROW + ' ' + C,
    'AI - Block': C, **{f'AI - Card link{n}': LINK for n in ('', ' 2', ' 3', ' 4', ' 5')}, **{f'AI - Image {n}': phone.LOGO for n in range(2, 6)},
    'Audit - Support the Financial Health': C, 'Audit - Each challenge is met': C, 'Audit - Prefer to talk': C,
}

if __name__ == '__main__' and 'live' in sys.argv:
    phone.live(375421, ROOT, 'css' in sys.argv)
