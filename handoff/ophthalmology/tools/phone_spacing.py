"""Phone spacing of this page (up to 767px); the logic is shared, see ../../neurosurgery/tools/phone.py.
`python3 phone_spacing.py live` patches only these values on the live page."""
import os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.append(os.path.join(ROOT, '..', 'neurosurgery', 'tools'))
import phone

CSS = [('[data-oph~=s3]{padding: 44px 16px 20px 16px !important;}', '[data-oph~=s3]{padding: 32px 16px 20px 16px !important;}')]
SPACING = {
    'Hero - Section': 'padding-top: 56px;',
    'Hero - Block 3': 'gap: 32px;',
    'Solutions - Block 2': 'gap: 28px;',
    'Services - Block 3': 'gap: 28px;',
    'Services - Card': 'margin-top: 28px;',
    **{f'Services - Block {n}': 'padding: 22px 22px 22px 22px;' for n in range(4, 12)},
    'Gains - Card': 'padding: 32px 24px 16px 24px;',
    'Gains - Block 6': 'margin-top: 10px;',
    'Subspecialties - Card 8': 'padding: 40px 28px 28px 28px;',
    'Subspecialties - Block 9': 'margin-top: 28px;',
    'Busy staff - Block 4': 'gap: 28px;',
    'Reasons - Card': 'gap: 28px; padding: 26px 20px 26px 20px;',
    'Reasons - Card 2': 'gap: 28px; padding: 26px 20px 26px 20px; margin-top: 16px;',
    'Reasons - Card 3': 'gap: 28px; padding: 26px 20px 26px 20px; margin-top: 16px;',
    'Reasons - Block 13': 'margin-top: 28px;',
    'Codes - Card': 'margin-top: 28px;',
    'Retina - Block 3': 'margin-top: 28px;',
    'Cataract - Block 7': 'margin-top: 28px;',
    'Cataract - Block 12': 'margin-top: 12px;',
    'Denials - Block 8': 'margin-top: 24px;',
    'Process - Card': 'padding: 40px 28px 28px 28px;',
    'Process - Steps': 'margin: 28px 0px 0px 0px;',
    'AI - Image': 'margin-top: 28px;',
    'AI - Block 7': 'margin-top: 28px;',
    'Testimonial - Block 3': 'gap: 28px;',
    'Testimonial - Block': 'margin: 24px 0px 18px 0px;',
    'FAQ - Block 2': 'gap: 28px;',
    'Audit - Section': 'padding: 56px 0px 56px 0px;',
    'Audit - Card': 'padding: 40px 28px 28px 28px; gap: 32px;',
}
CELL = 'padding: 0px 0px 0px 0px; grid-template-columns: minmax(0px, 1fr); gap: 2px; align-content: start;'
NAMES = ('Aflibercept (Eylea)', 'Aflibercept HD (Eylea HD)', 'Ranibizumab (Lucentis)', 'Faricimab (Vabysmo)', 'Bevacizumab (Avastin), repackaged')
CELLS = ('J0178', '1 mg', '2 mg', '2', 'J0177', '1 mg 2', '8 mg', '8', 'J2778', '0.1 mg', '0.5 mg', '5', 'J2777', '0.1 mg 2', '6 mg', '60',
         'Varies by payer', 'Varies', '1.25 mg', 'Per payer rule')
TEXT = {   # drug table: name on top, the four values in two even columns, so the card is filled
    **{f'Retina - Row {n}': 'display: grid; grid-template-columns: repeat(2, minmax(0px, 1fr)); gap: 12px 16px;' for n in range(2, 7)},
    **{f'Retina - {n}': 'padding: 0px 0px 0px 0px; grid-column: 1 / -1;' for n in NAMES},
    **{f'Retina - {n}': CELL for n in CELLS},
}
C, ROW, LINK, QUOTE = phone.C, phone.ROW, phone.LINK, phone.QUOTE
NUMBER = 'flex-direction: column; align-items: center; gap: 12px;'   # number above its title
STACK = 'grid-template-columns: minmax(0px, 1fr); justify-items: center; gap: 2px;'   # figure above its label
CENTER = {   # see the note in ../../neurosurgery/tools/phone.py
    'Hero - Ophthalmology Billing Services fo': C, 'Hero - MedCare MSO is committed': C, 'Hero - Block': ROW,
    'Results - Card': C, 'Results - 98.5%': STACK, 'Results - Block 2': STACK, 'Results - Block 3': STACK,
    'Solutions - Block': C,
    'Services - Block 12': C,
    'Gains - Block': ROW, 'Gains - What Your Eye Care': C,
    'Subspecialties - Block': C,
    'Busy staff - Block 3': C,
    'Reasons - 3 Reasons to Outsource': C, 'Reasons - Medical codes are complicated': C,
    'Reasons - Block 3': C, 'Reasons - Block': NUMBER, 'Reasons - Block 7': C, 'Reasons - Block 6': NUMBER, 'Reasons - Block 10': C, 'Reasons - Block 8': NUMBER,
    'Codes - Block': C,
    'Retina - Block': C,
    'Cataract - Cataract Surgery Billing': C, 'Cataract - Block': C, 'Cataract - Block 12': C,
    'Denials - Block': C,
    'Call to action - Block 2': C,
    'Process - Block': C,
    'AI - Block': C, **{f'AI - Card link{n}': LINK for n in ('', ' 2', ' 3', ' 4')}, **{f'AI - Image {n}': phone.LOGO for n in range(2, 6)},
    'Testimonial - Block 2': C, 'Testimonial - Block': QUOTE,
    'FAQ - Block': C,
    'Audit - Increase Your Practice': C, 'Audit - Send recent claims': C, 'Audit - 800-640-6409': 'display: block; ' + C,
}

if __name__ == '__main__' and 'live' in sys.argv:
    phone.live(375429, ROOT, 'css' in sys.argv)
