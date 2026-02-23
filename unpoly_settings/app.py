from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

DEFAULT_SETTINGS = {
    'profile': {
        'name': 'John Doe',
        'email': 'john@example.com',
        'bio': 'Software developer and tech enthusiast',
        'language': 'en',
        'timezone': 'UTC'
    },
    'notifications': {
        'email_notifications': True,
        'push_notifications': True,
        'marketing_emails': False,
        'weekly_digest': True,
        'new_features': True
    },
    'privacy': {
        'profile_public': True,
        'show_email': False,
        'show_activity': True,
        'allow_messages': True,
        'data_collection': False
    },
    'appearance': {
        'theme': 'light',
        'font_size': 'medium',
        'compact_mode': False,
        'animations': True,
        'sidebar_position': 'left'
    }
}

def get_settings():
    if 'settings' not in session:
        session['settings'] = DEFAULT_SETTINGS.copy()
    return session['settings']

def save_settings(settings):
    session['settings'] = settings
    session.modified = True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tab/<tab_name>')
def load_tab(tab_name):
    settings = get_settings()
    
    if tab_name not in ['profile', 'notifications', 'privacy', 'appearance']:
        return "Invalid tab", 400
    
    return render_template(
        f'tabs/{tab_name}.html',
        settings=settings[tab_name]
    )

@app.route('/save/<tab_name>', methods=['POST'])
def save_tab(tab_name):
    settings = get_settings()
    
    if tab_name == 'profile':
        settings['profile']['name'] = request.form.get('name', '')
        settings['profile']['email'] = request.form.get('email', '')
        settings['profile']['bio'] = request.form.get('bio', '')
        settings['profile']['language'] = request.form.get('language', 'en')
        settings['profile']['timezone'] = request.form.get('timezone', 'UTC')
    
    elif tab_name == 'notifications':
        settings['notifications']['email_notifications'] = 'email_notifications' in request.form
        settings['notifications']['push_notifications'] = 'push_notifications' in request.form
        settings['notifications']['marketing_emails'] = 'marketing_emails' in request.form
        settings['notifications']['weekly_digest'] = 'weekly_digest' in request.form
        settings['notifications']['new_features'] = 'new_features' in request.form
    
    elif tab_name == 'privacy':
        settings['privacy']['profile_public'] = 'profile_public' in request.form
        settings['privacy']['show_email'] = 'show_email' in request.form
        settings['privacy']['show_activity'] = 'show_activity' in request.form
        settings['privacy']['allow_messages'] = 'allow_messages' in request.form
        settings['privacy']['data_collection'] = 'data_collection' in request.form
    
    elif tab_name == 'appearance':
        settings['appearance']['theme'] = request.form.get('theme', 'light')
        settings['appearance']['font_size'] = request.form.get('font_size', 'medium')
        settings['appearance']['compact_mode'] = 'compact_mode' in request.form
        settings['appearance']['animations'] = 'animations' in request.form
        settings['appearance']['sidebar_position'] = request.form.get('sidebar_position', 'left')
    
    save_settings(settings)
    
    return '''
        <div class="success-notification" style="background: #d4edda; color: #155724; padding: 15px; border-radius: 8px; margin-bottom: 20px;">
            ✓ Settings saved successfully!
        </div>
    '''

@app.route('/reset/<tab_name>', methods=['POST'])
def reset_tab(tab_name):
    settings = get_settings()
    
    if tab_name in DEFAULT_SETTINGS:
        settings[tab_name] = DEFAULT_SETTINGS[tab_name].copy()
        save_settings(settings)
    
    return render_template(
        f'tabs/{tab_name}.html',
        settings=settings[tab_name]
    )

if __name__ == '__main__':
    app.run(debug=True, port=5004)