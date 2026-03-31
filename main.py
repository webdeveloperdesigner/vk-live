from nicegui import ui, app
import os

# --- Configuration & Styling ---
# Map static assets for images and CSS
app.add_static_files('/assets', './assets')

# Global Theme Definition (Injected CSS)
ui.add_head_html('''
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
''')

# Tactical Background & HUD Overlays
ui.add_head_html('''
    <div class="india-map-bg"></div>
    <div class="scanlines"></div>
''')

# --- Project Registry (Single Source of Truth) ---
projects = [
    {
        'id': 'direct-upload',
        'title': 'Direct Upload',
        'desc': 'High-speed asset deployment to the Cloudflare edge.',
        'category': 'dev',
        'status': 'Live',
        'status_class': 'status-live',
        'icon': 'assets/cloud-upload.svg',
        'link': 'https://developers.cloudflare.com/pages/platform/direct-uploads',
        'tags': ['Cloudflare', 'Edge']
    },
    {
        'id': 'identity-matrix',
        'title': 'Identity Matrix',
        'desc': 'Sovereign Developer HUD (v7.0.2). Tactical identity system.',
        'category': 'identity',
        'status': 'Active',
        'status_class': 'status-live',
        'icon': 'assets/terminal.svg',
        'link': '#',
        'tags': ['React', 'HUD']
    },
    {
        'id': 'health-pulse',
        'title': 'Health Pulse',
        'desc': 'AI-driven healthcare diagnostics and predictive analysis.',
        'category': 'ai',
        'status': 'Beta',
        'status_class': 'status-beta',
        'icon': 'assets/terminal.svg',
        'link': '#',
        'tags': ['Python', 'ML']
    },
    {
        'id': 'devtracker',
        'title': 'DevTracker',
        'desc': 'Operational security monitoring and historical reports.',
        'category': 'security',
        'status': 'WIP',
        'status_class': 'status-wip',
        'icon': 'assets/terminal.svg',
        'link': 'coming-soon.html',
        'tags': ['Node.js', 'SecOps']
    }
]

# --- State Management ---
current_filter = 'all'

# --- UI Components ---
def project_card(project):
    """Render a high-fidelity project card."""
    with ui.link(target=project['link']).classes(f"project-card cat-{project['category']}"):
        with ui.element('div').classes('card-header'):
            ui.label(project['status']).classes(f"status-badge {project['status_class']}")
            ui.image(project['icon']).classes('w-6 h-6')
            
        with ui.element('div').classes('card-content'):
            ui.label(project['title']).classes('text-2xl font-bold')
            ui.label(project['desc']).classes('text-muted text-sm')
            
        with ui.element('div').classes('card-footer'):
            for tag in project['tags']:
                ui.label(tag).classes('tech-tag')

@ui.page('/')
def hub():
    with ui.element('main').classes('container'):
        # --- Hero Section ---
        with ui.element('header').classes('hero'):
            ui.label('Example project').classes('subtitle')
            ui.label('Welcome to VK Live').classes('text-4xl md:text-6xl font-bold tracking-tight')
            ui.label('Explore high-fidelity engineering projects and tactical demonstrations deployed across the global edge network.').classes('text-xl opacity-80 max-w-2xl mx-auto')
            
            with ui.row().classes('quick-access justify-center gap-8 my-8'):
                with ui.link(target='/contact').classes('access-link'):
                     ui.image('assets/terminal.svg').style('filter: invert(1); width: 20px;')
                     ui.label('Wrangler CLI')
                with ui.link(target='/status').classes('access-link'):
                     ui.image('assets/cloud-upload.svg').style('filter: invert(1); width: 20px;')
                     ui.label('Dashboard')
            
            ui.link('Explore Projects', target='#hub-start').classes('btn-explore')

        # --- Hub Intro & Filters ---
        with ui.element('section').classes('hub-intro').props('id=hub-start'):
            ui.label('Project Matrix').classes('text-3xl font-bold')
            
            with ui.element('nav').classes('filters mt-4'):
                ui.button('All Modules', on_click=lambda: filter_projects('all')).classes('filter-btn')
                ui.button('Development', on_click=lambda: filter_projects('dev')).classes('filter-btn')
                ui.button('Intelligence', on_click=lambda: filter_projects('ai')).classes('filter-btn')
                ui.button('Identity', on_click=lambda: filter_projects('identity')).classes('filter-btn')
                ui.button('Security', on_click=lambda: filter_projects('security')).classes('filter-btn')

        # --- Project Grid ---
        matrix_container = ui.element('section').classes('project-matrix')
        
        def render_matrix(cat='all'):
            matrix_container.clear()
            with matrix_container:
                for p in projects:
                    if cat == 'all' or p['category'] == cat:
                        project_card(p)
                        
        def filter_projects(cat):
            render_matrix(cat)
            
        render_matrix()

        # --- Tactical Terminal (New V2 Component) ---
        with ui.element('section').classes('mt-12 opacity-80'):
            ui.label('ENGINEERING LOGS (LIVE)').classes('text-xs color-primary tracking-widest font-bold mb-4')
            with ui.element('div').classes('utility-card p-6 overflow-hidden'):
                console = ui.label('> System initialized. Awaiting deployment...').classes('font-mono text-xs text-muted leading-relaxed')
                
                def update_logs():
                    import random
                    logs = [
                        'Checking Cloudflare Pages deployment status...',
                        'Asset synchronization complete (v7.0.2).',
                        'Edge node cluster optimized (Asia Southeast).',
                        'Intelligence Module: Diagnostics complete.',
                        'Sovereign Identity verified at global edge.'
                    ]
                    console.text = f"> {random.choice(logs)}"
                ui.timer(3.0, update_logs)

        # --- High-Fidelity Footer ---
        with ui.element('footer').classes('main-footer'):
            with ui.element('div').classes('footer-grid'):
                # Brand Column
                with ui.element('div').classes('footer-col brand'):
                    ui.label('VK Live').classes('text-2xl font-bold mb-4')
                    ui.label('High-fidelity engineering projects and tactical demonstrations deployed across the global edge network.').classes('text-sm opacity-60')
                    with ui.element('div').classes('identity-badge mt-4'):
                        ui.label('Sovereign Identity v7.0')
                
                # Navigation & Support Columns
                with ui.element('div').classes('footer-col'):
                    ui.label('Navigation').classes('font-bold mb-4 uppercase tracking-widest text-xs color-primary')
                    with ui.element('ul').classes('footer-links'):
                        ui.link('System Status', target='/status')
                        ui.link('Privacy Policy', target='/privacy')
                        ui.link('Terms & Conditions', target='/tc')
                
                with ui.element('div').classes('footer-col'):
                    ui.label('Support').classes('font-bold mb-4 uppercase tracking-widest text-xs color-primary')
                    with ui.element('ul').classes('footer-links'):
                        ui.link('Security Protocol', target='/security')
                        ui.link('Contact Terminal', target='/contact')
                        ui.link('Stealth Modules', target='/coming-soon')

            # Bottom Section with Logo Strip
            with ui.element('div').classes('footer-bottom'):
                with ui.element('div').classes('footer-logos'):
                    with ui.link(target='https://railway.app/'): ui.image('assets/railway.png')
                    with ui.link(target='https://www.netlify.com/'): ui.image('assets/Netlify_Logo_0.svg')
                    with ui.link(target='https://render.com/'): ui.image('assets/render.svg')
                    with ui.link(target='https://vercel.com/'): ui.image('assets/vercel.svg')
                    with ui.link(target='https://www.pythonanywhere.com/'): ui.image('assets/PythonAnywhere Symbol SVG.svg')
                    with ui.link(target='https://pages.cloudflare.com/'): ui.image('assets/cloudflare-pages.svg')
                ui.label('© 2024 VK Live. All rights reserved.').classes('copyright mt-4')

# --- Standalone Pages ---
def standalone_layout(title_text, subtitle_text):
    """Common layout for standalone sub-pages."""
    with ui.element('main').classes('container'):
        with ui.link(target='/').classes('back-btn'):
            ui.html('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>')
            ui.label('Command Center')
            
        with ui.element('section').classes('sub-page'):
            with ui.element('header'):
                ui.label(title_text).classes('text-4xl font-bold uppercase tracking-widest mb-4')
                ui.label(subtitle_text).classes('text-lg opacity-60')
            yield

@ui.page('/status')
def status_page():
    with standalone_layout('SYSTEM STATUS', 'Real-time monitor of VK Live core infrastructure.'):
        with ui.element('div').classes('status-grid'):
            services = [
                ('Edge Network', 'Healthy'),
                ('Sovereign Identity Hub', 'Healthy'),
                ('Deployment Pipeline', 'Active'),
                ('Intelligence API', 'Degraded (Self-Healing)')
            ]
            for name, status in services:
                with ui.element('div').classes('status-item'):
                    ui.element('div').classes('status-indicator')
                    ui.label(f"{name}: {status}").classes('font-medium')

@ui.page('/privacy')
def privacy_page():
    with standalone_layout('PRIVACY POLICY', 'Ensuring data sovereignty within the VK Live ecosystem.'):
        with ui.element('div').classes('document-content'):
            ui.label('Our Commitment').classes('text-xl font-bold mt-8 mb-4')
            ui.label('At VK Live, we believe that privacy is a fundamental human right. This hub is designed to be as decentralized as possible.').classes('mb-4')

@ui.page('/tc')
def tc_page():
    with standalone_layout('TERMS & CONDITIONS', 'Governing the use of the VK Live Hub.'):
        with ui.element('div').classes('document-content'):
            ui.label('Usage Rights').classes('text-xl font-bold mt-8 mb-4')
            ui.label('All materials on this site are for demonstration purposes only. Commercial reuse is prohibited.').classes('mb-4')

@ui.page('/security')
def security_page():
    with standalone_layout('SECURITY POLICY', 'The core foundation of the VK Live engineering standards.'):
        with ui.element('div').classes('document-content'):
            ui.label('Protection Architecture').classes('text-xl font-bold mt-8 mb-4')
            ui.label('All VK Live projects are built with security as a primary requirement.').classes('mb-4')

@ui.page('/contact')
def contact_page():
    with standalone_layout('CONTACT TERMINAL', 'Initialize a secure transmission to Vivek.'):
        with ui.element('div').classes('document-content'):
            with ui.element('form').classes('contact-form'):
                ui.input(label='Identity (Name)').classes('w-full')
                ui.input(label='Communication Channel (Email)').classes('w-full')
                ui.textarea(label='Payload (Message)').classes('w-full')
                ui.button('Transmit Data').classes('btn-explore mt-4')

@ui.page('/coming-soon')
def coming_soon_page():
    with ui.element('main').classes('container'):
        with ui.link(target='/').classes('back-btn'):
            ui.html('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>')
            ui.label('Command Center')
            
        with ui.element('section').classes('sub-page'):
            with ui.element('div').classes('stealth-wrapper'):
                with ui.element('div').classes('radar-container'):
                    for _ in range(3): ui.element('div').classes('radar-pulse')
                
                with ui.element('div').classes('stealth-header'):
                    ui.label('ENCRYPTED TRANSMISSION').classes('text-xs color-primary tracking-widest mb-4 opacity-80')
                    ui.label('MODULE: STEALTH MODE').classes('glitch-text text-5xl font-extrabold').props('data-text="MODULE: STEALTH MODE"')

                ui.label('Deployment cycle initialized. This engineering module is currently operating in stealth mode.').classes('text-center my-8 text-lg')
                ui.button('Initialize Notification').classes('btn-explore w-full')

# --- Initialization ---
ui.run(title='VK Live | Pure Python Command Center', port=8080)
