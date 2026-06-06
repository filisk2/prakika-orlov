{% extends "base.html" %}

{% block content %}
<div class="glass-card">
    <div class="glass-card-header">
        <h5><i class="fas fa-user-shield"></i> {% if user %}Редактировать{% else %}Добавить{% endif %} пользователя</h5>
    </div>
    
    <form method="POST">
        <div style="margin-bottom: 20px;">
            <label for="username">Имя пользователя {% if not user %}<span style="color: #ff0066;">*</span>{% endif %}</label>
            <input type="text" class="form-control" id="username" name="username" 
                   value="{{ user.username if user else '' }}" {% if user %}readonly{% endif %} required>
        </div>
        
        <div style="margin-bottom: 20px;">
            <label for="email">Email <span style="color: #ff0066;">*</span></label>
            <input type="email" class="form-control" id="email" name="email" 
                   value="{{ user.email if user else '' }}" required>
        </div>
        
        <div style="margin-bottom: 20px;">
            <label for="password">
                Пароль {% if not user %}<span style="color: #ff0066;">*</span>{% else %}<span style="color: #00ffff;">(оставьте пустым, чтобы не менять)</span>{% endif %}
            </label>
            <input type="password" class="form-control" id="password" name="password" 
                   {% if not user %}required{% endif %}>
            {% if not user %}
            <small style="color: rgba(255,255,255,0.5);">Минимум 4 символа</small>
            {% endif %}
        </div>
        
        <div style="margin-bottom: 20px;">
            <label for="role">Роль</label>
            <select class="form-control" id="role" name="role">
                <option value="manager" {% if user and user.role == 'manager' %}selected{% endif %}>⚙️ Менеджер (управление турами, клиентами, заявками)</option>
                <option value="admin" {% if user and user.role == 'admin' %}selected{% endif %}>👑 Администратор (полный доступ)</option>
                <option value="viewer" {% if user and user.role == 'viewer' %}selected{% endif %}>👁️ Наблюдатель (только просмотр)</option>
            </select>
        </div>
        
        {% if user %}
        <div style="margin-bottom: 20px;">
            <label>
                <input type="checkbox" name="is_active" {% if user.is_active %}checked{% endif %}>
                Активен
            </label>
        </div>
        {% endif %}
        
        <div style="display: flex; gap: 10px;">
            <button type="submit" class="btn-neon">
                <i class="fas fa-save"></i> Сохранить
            </button>
            <a href="{{ url_for('users_list') }}" class="btn-warning-neon" style="padding: 10px 20px; text-decoration: none;">
                <i class="fas fa-times"></i> Отмена
            </a>
        </div>
    </form>
</div>
{% endblock %}