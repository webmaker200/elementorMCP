"""White paper "Where automation stops and accountability starts" (post type whitepaper), Elementor V4, from
"MedCare MSO White Paper Design - White Paper Inner Page.html".

- the design's header / footer are not built (site templates); the copy is the design's, word for word;
- full width: sections use the site class parent-container, H1 heading-main, H2 specialties-heading, copy global-text;
  everything else is a local style;
- icons are base64 SVGs in pseudo-elements (the Media Library refuses SVG uploads);
- PDF_URL: set it once the PDF is in the Media Library -> the form then also redirects to it, like the other white papers.
"""
import base64
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, '..', 'media.json')))
SITE = 'https://medcaredemo.online/medcare/'
DEMO_URL = 'https://medcaremso.com/request-demo/'  # live site, on request
PDF_URL = 'https://medcaredemo.online/medcare/wp-content/uploads/2026/12/MedCare-MSO-Human-Oversight-White-Paper-December-2026.pdf'
W = 'white-paper-human-oversight-rcm-'

INK, SLATE, MUTE, BLUE, BLUE_H, NAVY, WASH = '#14212B', '#4A5966', '#566470', '#0367A1', '#034D77', '#023B5C', '#F3F8FC'
F = 'font-family: var(--Poppins);'
EASE = '0.18s cubic-bezier(0.2,0,0,1)'
FOCUS = '&:focus-visible{outline: 3px solid #3A96CC; outline-offset: 3px;}'
ARROW, DOWN, CHECK = 'M3 8h10M9 4l4 4-4 4', 'M8 3v10M4 9l4 4 4-4', 'M3 8.5l3.5 3.5L13 5'


def icon(path, color):
    s = (f"<svg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 16 16' fill='none' stroke='{color}' "
         f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='{path}'/></svg>")
    return "url('data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode() + "')"


class B:
    def __init__(self):
        self.cfg, self.style, self.classes = {}, {}, {}

    def el(self, tag, cid, kids='', cfg=None, css='', cls=None):
        assert cid not in self.style and cid not in self.cfg and cid not in self.classes, cid
        if cfg:
            self.cfg[cid] = cfg
        if css:
            self.style[cid] = ' '.join(css.split())
        if cls:
            self.classes[cid] = cls
        return f'<{tag} configuration-id="{cid}">{kids}</{tag}>'


b = B()


def box(cid, kids, css='', link=None, anchor=None, tag=None, label=None):
    cfg = {}
    if link:
        cfg['link'] = {'destination': link}
    if anchor:
        cfg['_cssid'] = anchor
    if tag:
        cfg['tag'] = tag
    if label:
        cfg['attributes'] = [{'key': 'aria-label', 'value': label}]
    return b.el('e-div-block', cid, kids, cfg=cfg or None, css='padding: 0px; min-width: 0px; ' + css)  # base: padding 10px, min-width 30px


def t(size, lh, color, weight=400, ls=None, extra=''):
    size = f'{size}px' if isinstance(size, (int, float)) else size
    return (f'{F} font-size: {size}; line-height: {lh}; font-weight: {weight}; color: {color}; margin: 0px; '
            + (f'letter-spacing: {ls}; ' if ls else '') + extra)


def p(cid, html, css='', cls=None):
    return b.el('e-paragraph', cid, cfg={'paragraph': html}, css=css, cls=cls)


def h(cid, tag, title, css='', cls=None):
    return b.el('e-heading', cid, cfg={'tag': tag, 'title': title}, css=css, cls=cls)


def img(cid, name, css, alt=''):
    return b.el('e-image', cid, cfg={'image': {'src': {'id': M[W + name]['id'], 'alt': alt}, 'size': 'full'}}, css=css)


def section(cid, kids, css, anchor=None):
    cfg = {'tag': 'section'}
    if anchor:
        cfg['_cssid'] = anchor
    return b.el('e-flexbox', cid, kids, cfg=cfg, cls=['parent-container'], css=(
        'display: flex; flex-direction: column; align-items: stretch; gap: 0px; width: 100%; position: relative; ' + css))


def circle(path, color):
    return (f'&::after{{content: ""; flex-shrink: 0; width: 40px; height: 40px; box-sizing: border-box; border: 2px solid {color}; border-radius: 999px; '
            f'background-image: {icon(path, color)}; background-position: center center; background-repeat: no-repeat; background-size: 16px 16px;}} ')


BTN = ('display: inline-flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 14px; height: 56px; padding: 0px 7px 0px 26px; '
       f'border-radius: 999px; box-sizing: border-box; text-decoration: none; cursor: pointer; transition: background-color {EASE}, border-color {EASE}, color {EASE}; {FOCUS} ')
LOOK = {  # the design's .btn-solid / .btn-line / .btn-white and their hover states
    'solid': (f'background-color: {BLUE}; border: 2px solid {BLUE}; &:hover{{background-color: {BLUE_H}; border-color: {BLUE_H};}} ', '#FFFFFF'),
    'line': (f'background-color: rgba(255,255,255,0.35); border: 2px solid {BLUE}; &:hover{{background-color: #FFFFFF;}} ', BLUE),
    'white': ('background-color: rgba(255,255,255,0.1); border: 2px solid #FFFFFF; &:hover{background-color: rgba(255,255,255,0.2);} ', '#FFFFFF')}


def btn(cid, label, url, kind, path=ARROW, css=''):
    look, col = LOOK[kind]
    return box(cid, p(cid + 't', label, css=t(15, 1, col, 500, None, 'white-space: nowrap;')), link=url,
               css=BTN + 'width: max-content; max-width: 100%; ' + look + circle(path, col) + css)


H2 = ('font-size: 38px; line-height: 1.2; letter-spacing: -0.035em; font-weight: 400; '
      f'color: {INK}; @media(--tablet_extra){{line-height: 1.2;}} @media(--tablet){{font-size: 32px; line-height: 1.2;}} @media(--mobile_extra){{line-height: 1.2;}} @media(--mobile){{font-size: 28px; line-height: 1.2;}} ')


# ---------------------------------------------------------------- 1. hero
def hero():
    crumb = lambda i, s, c=MUTE: p(f'bc{i}', s, css=t(13, 1.5, c))
    crumbs = box('bc', crumb(1, 'Resources') + crumb(2, '/')
                 + box('bc3l', p('bc3', 'White papers', css=t(13, 1.5, BLUE, 400, None, f'transition: color {EASE};')), link=SITE + 'whitepapers/',
                       css=f'display: block; width: max-content; text-decoration: none; {FOCUS} &:hover p{{color: {BLUE_H};}}')
                 + crumb(4, '/') + crumb(5, 'AI in RCM', INK), tag='nav', label='Breadcrumb',
                 css='display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 10px;')
    h1 = h('h1', 'h1', '<span>Where automation stops</span> <span>and accountability starts</span>', cls=['heading-main'], css=(
        f'{F} font-size: 56px; line-height: 1.1; letter-spacing: -0.045em; font-weight: 300; color: {INK}; margin: 0px; '
        f'& span{{display: block;}} & span:last-child{{font-weight: 400; color: {BLUE};}} '
        '@media(--laptop){font-size: 3.85vw;} @media(--tablet_extra){line-height: 1.1;} @media(--tablet){line-height: 1.1;} '  # the class sets px line-heights
        '@media(--mobile_extra){font-size: 52px; line-height: 1.1;} @media(--mobile){font-size: 7.4vw; line-height: 1.1;}'))
    lead = p('h-lead', 'A practical framework for decision authority, exception review, and responsible automation in U.S. revenue cycle operations.',
             cls=['global-text'], css=t(20, 1.6, SLATE, 400, None, 'max-width: 540px; @media(--tablet_extra){font-size: 18px;} @media(--mobile){font-size: 17px;}'))
    btns = box('h-btns', btn('hb1', 'Download the paper', '#download', 'solid', DOWN, '@media(--mobile){width: 100%;}')
               + btn('hb2', 'Request a Demo', DEMO_URL, 'line', ARROW, '@media(--mobile){width: 100%;}'),
               css='display: flex; flex-direction: row; flex-wrap: wrap; gap: 14px;')
    facts = ''.join(box(f'hf{i}', p(f'hf{i}a', a, css=t(14, 1.5, MUTE)) + p(f'hf{i}b', v, css=t(14, 1.5, INK, 500)), css='display: block; width: max-content;')
                    for i, (a, v) in enumerate((('Published', 'December 2026'), ('Length', '25 pages'), ('Evidence', '12 cited sources'))))
    facts = box('hf', facts, css=('display: flex; flex-direction: row; flex-wrap: wrap; column-gap: 44px; row-gap: 16px; margin-top: 12px; padding-block-start: 24px; '
                                  'border-top: 1px solid rgba(3,103,161,0.16);'))
    left = box('h-l', crumbs + h1 + lead + btns + facts,
               css='display: flex; flex-direction: column; gap: 28px; width: 53%; @media(--mobile_extra){width: 100%;}')

    page = 'position: absolute; display: block; height: auto; max-width: none; '
    ring = '0px 0px 0px 1px rgba(3,103,161,0.12), '
    stack = box('h-r', img('hi3', 'page-20', page + f'right: 0px; top: 11%; width: 60%; box-shadow: {ring}0px 24px 60px 0px rgba(2,40,66,0.12);')
                + img('hi2', 'page-10', page + f'right: 12%; top: 5.5%; width: 67%; box-shadow: {ring}0px 24px 60px 0px rgba(2,40,66,0.16);')
                + img('hi1', 'cover-december-2026', page + f'left: 0px; top: 0px; width: 76%; box-shadow: {ring}0px 36px 80px -10px rgba(2,40,66,0.38);',
                      'Cover of the white paper: a clinician reviewing performance data with a colleague'),
                css='display: block; position: relative; width: 42%; max-width: 540px; aspect-ratio: 540 / 560; '
                    '@media(--mobile_extra){width: 100%; margin-inline: auto;}')
    row = box('h-row', left + stack, css=('display: flex; flex-direction: row; justify-content: space-between; align-items: center; width: 100%; '
                                          '@media(--mobile_extra){flex-direction: column; align-items: stretch; gap: 40px;}'))
    return section('s-hero', row, css=('padding-block-start: 72px; padding-block-end: 112px; '
                                       '@media(--tablet){padding-block-start: 48px; padding-block-end: 80px;} '
                                       '@media(--mobile){padding-block-start: 40px; padding-block-end: 72px;}'))


# ---------------------------------------------------------------- 2. summary + download form
INTRO = ('AI is entering daily revenue cycle work, from coding assistance to denial triage. But an automated recommendation is not the same as an accountable '
         'decision. This paper outlines a practical human oversight model for U.S. provider organizations: where controls belong, who owns the final action, '
         'which exceptions need qualified review, and how leaders can monitor performance after deployment. It connects current RCM research with NIST risk '
         'management principles, CMS payment integrity expectations, and HIPAA safeguards without treating every automation tool as the same type of AI.')
TAKEAWAYS = [
    'Classify each workflow by the consequences of error, not the vendor label attached to the tool.',
    'Keep coding judgment, clinical documentation questions, coverage disputes, and sensitive patient decisions under qualified human review.',
    'Give low-risk, validated tasks clear permission to run automatically, with sampling and rollback controls.',
    'Assign one accountable operational owner and record who reviewed, approved, overrode, or released consequential actions.',
    'Measure override quality, exception backlog, error severity, denial rate, and downstream impact alongside productivity.',
    'Treat privacy, business associate obligations, model changes, and vendor performance as ongoing governance responsibilities.',
    'Use a phased rollout to earn autonomy through demonstrated outcomes rather than assume it at launch.']


def form():
    label = t(13, 1.5, INK, 500, None, 'display: block; width: 100%;')
    field = (f'{F} display: block; width: 100%; height: 48px; box-sizing: border-box; padding: 0px 14px; margin: 0px; border: 0px; border-radius: 8px; '
             f'background-color: {WASH}; font-size: 16px; font-weight: 400; line-height: 1.5; color: {INK}; box-shadow: inset 0px 0px 0px 1px rgba(3,103,161,0.22); '
             f'transition: box-shadow {EASE}; &:hover{{box-shadow: inset 0px 0px 0px 1px rgba(3,103,161,0.45);}} {FOCUS}')
    kids = box('f-hd', h('f-h', 'h2', 'Get the full paper', css=t(24, 1.25, INK, 500, '-0.03em'))
               + p('f-p', 'Free PDF, 25 pages.', css=t(14, 1.6, SLATE)), css='display: flex; flex-direction: column; gap: 6px; width: 100%;')
    for key, lab, typ in (('name', 'Name', 'text'), ('email', 'Email', 'email'), ('phone', 'Phone number', 'tel'), ('company', 'Company', 'text')):
        kids += box(f'ff-{key}', b.el('e-form-label', f'fl-{key}', cfg={'text': lab, 'input-id': f'wp-{key}'}, css=label)
                    + b.el('e-form-input', f'fi-{key}', cfg={'type': typ, 'placeholder': '', 'required': True, 'autocomplete': True, '_cssid': f'wp-{key}',
                                                             'webmcp-param-description': f'{lab} of the person requesting the white paper.'}, css=field),
                    css='display: flex; flex-direction: column; gap: 6px; width: 100%;')
    kids += b.el('e-form-submit-button', 'f-sub', cfg={'text': 'Download white paper'}, css=(
        BTN + f'display: flex; width: 100%; margin-top: 4px; {F} font-size: 15px; font-weight: 500; line-height: 1; color: #FFFFFF; '
        + LOOK['solid'][0] + circle(DOWN, '#FFFFFF')))
    kids += p('f-note', f'See how we handle your details in our <a href="{SITE}privacy-policy/">privacy policy</a>.', css=t(12.5, 1.55, MUTE, 400, None, (
        f'& a{{color: {BLUE}; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; transition: color {EASE};}} & a:hover{{color: {BLUE_H};}}')))
    done = box('ok-in', box('ok-ic', '', css=(
                    'display: block; width: 48px; height: 48px; border-radius: 999px; background-color: #F1F8EC; '
                    f'&::before{{content: ""; display: block; width: 48px; height: 48px; background-image: {icon(CHECK, "#486323")}; '
                    'background-position: center center; background-repeat: no-repeat; background-size: 20px 20px;}'))
               + h('ok-h', 'h2', 'Thank you, your paper is ready', css=t(24, 1.25, INK, 500, '-0.03em'))
               + p('ok-p', 'Want to see how named ownership, exception review, and audit trails work in everyday billing?', css=t(15, 1.65, SLATE))
               + btn('ok-b', 'Book a demo', DEMO_URL, 'line'),
               css='display: flex; flex-direction: column; align-items: flex-start; gap: 16px; text-align: left;')
    kids += b.el('e-form-success-message', 'f-ok', done, css='padding: 0px; background-color: transparent; text-align: left;')
    kids += b.el('e-form-error-message', 'f-err', p('f-errt', 'Something went wrong. Please check the fields and try again.', css=t(14, 1.5, '#B3261E')),
                 css='padding: 0px; background-color: transparent; text-align: left;')
    cfg = {'form-name': 'Download White Paper: Where automation stops and accountability starts',
           'actions-after-submit': ['collect-submissions', 'email'] + (['redirect'] if PDF_URL else []),
           'email': {'to': ['mkamran@medcaremso.com', 'ikhan@medcaremso.com', 'fashraf@medcaremso.com'],  # same as the white paper template form
                     'subject': 'New white paper download: Where automation stops and accountability starts',
                     'message': '[all-fields]', 'from': 'email@medcaremso.com', 'from-name': 'MedCare MSO', 'send-as': 'html'},
           'webmcp-tool-name': 'request_human_oversight_white_paper',
           'webmcp-tool-description': 'Requests the white paper PDF: needs name, email, phone number and company.'}
    if PDF_URL:
        cfg['redirect_url'] = PDF_URL
    return b.el('e-form', 'f', kids, cfg=cfg, css='display: flex; flex-direction: column; align-items: stretch; gap: 18px; width: 100%; padding: 0px; margin: 0px;')


def summary():
    items = ''
    for i, s in enumerate(TAKEAWAYS):
        last = i == len(TAKEAWAYS) - 1
        dot = b.el('e-list-item-marker', f'tk{i}m', box(f'tk{i}d', '', css=f'display: block; width: 8px; height: 8px; border-radius: 999px; background-color: {BLUE};'),
                   css='flex-shrink: 0; width: 26px; padding-inline-start: 2px; box-sizing: border-box;')
        txt = b.el('e-list-item-content', f'tk{i}c', p(f'tk{i}p', s, css=t(16.5, 1.65, INK)), css='padding: 0px;')
        items += b.el('e-list-item', f'tk{i}', dot + txt, css=(
            f'display: flex; flex-direction: row; align-items: flex-start; gap: 2px; font-size: 16.5px; line-height: 1.65; padding: 18px 0px {0 if last else 18}px 0px; '
            + ('' if last else 'border-bottom: 1px solid rgba(3,103,161,0.14);')))
    left = box('su-l', h('su-h1', 'h2', 'Introduction', cls=['specialties-heading'], css=F + ' margin: 0px 0px 24px 0px; ' + H2)
               + p('su-p', INTRO, cls=['global-text'], css=t(17, 1.8, SLATE, 400, None, '@media(--mobile){font-size: 16px;}'))
               + h('su-h2', 'h2', 'Key Takeaways', cls=['specialties-heading'], css=F + ' margin: 64px 0px 12px 0px; ' + H2 + '@media(--mobile){margin-top: 48px;}')
               + b.el('e-list', 'tk', items, cfg={'show_markers': True}, css='display: flex; flex-direction: column; gap: 0px; padding: 0px; margin: 0px;'),
               css='display: block; width: 60%; @media(--mobile_extra){width: 100%;}')
    card = box('dl-c', form(), css=('display: block; padding: 32px; border-radius: 16px; background-color: #FFFFFF; '
                                    'box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.14), 0px 24px 60px 0px rgba(2,40,66,0.12); @media(--mobile){padding: 24px;}'))
    aside = box('dl', card, tag='aside', anchor='download', label='Download the white paper', css=(
        'display: block; position: sticky; top: 112px; width: 33%; scroll-margin-top: 104px; @media(--tablet_extra){width: 36%;} '
        '@media(--mobile_extra){position: static; width: 100%;}'))
    row = box('su-row', left + aside, css=('display: flex; flex-direction: row; justify-content: space-between; align-items: flex-start; width: 100%; '
                                           '@media(--mobile_extra){flex-direction: column; align-items: stretch; gap: 48px;}'))
    return section('s-sum', row, anchor='summary', css=('background-color: #FFFFFF; scroll-margin-top: 40px; padding-block-start: 112px; padding-block-end: 112px; '
                                                        '@media(--tablet){padding-block-start: 80px; padding-block-end: 80px;} '
                                                        '@media(--mobile){padding-block-start: 72px; padding-block-end: 72px;}'))


# ---------------------------------------------------------------- 3. demo band
def demo():
    left = box('d-l', h('d-h', 'h2', 'Schedule a free Demo', cls=['specialties-heading'], css=(
                   f'{F} font-size: 36px; font-weight: 300; letter-spacing: -0.04em; line-height: 1.15; color: #FFFFFF; margin: 0px; @media(--tablet_extra){{line-height: 1.15;}} @media(--tablet){{line-height: 1.15;}} @media(--mobile_extra){{line-height: 1.15;}} @media(--mobile){{font-size: 27px; line-height: 1.15;}}'))
               + p('d-p', 'A member of our team will get in touch with you in 12 hours.', css=t(16, 1.6, 'rgba(255,255,255,0.9)')),
               css='display: flex; flex-direction: column; gap: 8px; width: auto; max-width: 100%;')
    call = box('d-c', p('d-cl', 'Call us at', css=t(13, 1.5, '#9CD8F6'))
               + box('d-ca', p('d-cn', '800-640-6409', css=t(24, 1.3, '#FFFFFF', 400, '-0.02em', 'white-space: nowrap;')), link='tel:+18006406409',
                     css=f'display: block; width: max-content; text-decoration: none; {FOCUS}'), css='display: flex; flex-direction: column; gap: 2px; width: max-content;')
    right = box('d-r', call + btn('d-b', 'Request demo', DEMO_URL, 'white'),
                css='display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; column-gap: 40px; row-gap: 24px; width: auto; max-width: 100%;')
    band = box('d', left + right, css=(f'display: flex; flex-direction: row; flex-wrap: wrap; justify-content: space-between; align-items: center; column-gap: 48px; row-gap: 28px; '
                                       f'width: 100%; padding: 48px; border-radius: 24px; background-color: {NAVY}; @media(--tablet){{padding: 38px;}} @media(--mobile){{padding: 28px;}}'))
    return section('s-demo', band, anchor='callback', css=('scroll-margin-top: 110px; padding-block-start: 64px; padding-block-end: 64px; '
                                                           '@media(--tablet){padding-block-start: 48px; padding-block-end: 48px;} '
                                                           '@media(--mobile){padding-block-start: 40px; padding-block-end: 40px;}'))


PAGE_BG = (f'background-color: {WASH}; background-image: '
           'radial-gradient(ellipse 900px 700px at 88% -80px, rgba(156,216,246,0.42) 0%, rgba(156,216,246,0) 70%), '
           'radial-gradient(ellipse 800px 700px at -6% 140px, rgba(156,216,246,0.28) 0%, rgba(156,216,246,0) 70%);')


def payload(pid, dry=False):
    global b
    b = B()
    xml = b.el('e-flexbox', 'page', hero() + summary() + demo(), css=(
        f'display: flex; flex-direction: column; align-items: stretch; gap: 0px; width: 100%; padding: 0px; {PAGE_BG}'))
    return {'post_id': pid, 'xml_structure': xml, 'element_config': b.cfg, 'style': b.style, 'classes': b.classes, 'mode': 'replace_children', 'dry_run': dry}


# Things V4 local styles can't hold. Scoped to pages that contain this widget; nothing depends on post or element IDs
# except the footer band (the site footer's orange "Schedule a free Demo", which would repeat section 3 word for word).
HELPER = """<style>
html{scroll-behavior:smooth}
.elementor:has(.whp-page-js) p,.elementor:has(.whp-page-js) li{text-wrap:pretty}
.elementor:has(.whp-page-js) form.form-state-success>*:not([data-element_type="e-form-success-message"]){display:none!important}
body:has(.whp-page-js) [data-elementor-type="footer"]>[data-id="11278b4"]{display:none!important}
.whp-page-js{position:absolute!important;width:0!important;height:0!important;overflow:hidden;pointer-events:none}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.elementor:has(.whp-page-js) *{transition:none!important}}
</style>"""
