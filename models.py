{% extends "base.html" %}

{% block content %}
<div class="glass-card">
    <div class="glass-card-header">
        <h5><i class="fas fa-user-shield"></i> Управление пользователями</h5>
        <a href="{{ url_for('users_create') }}" class="btn-neon">
            <i class="fas fa-plus"></i> Добавить пользователя
        </a>
    </div>
    
    <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse;">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Имя пользователя</th>
                    <th>Email</th>
                    <th>Роль</th>
                    <th>Статус</th>
                    <th>Действия</th>
                </tr>
            </thead>
            <tbody>
                {% for user in users %}
                <tr>
                    <td>{{ user.id }}</td>
                    <td>{{ user.username }} {% if user.id == current_user.id %}<span style="color: #00ffff;">(вы)</span>{% endif %}</td>
                    <td>{{ user.email }}</td>
                    <td>
                        {% if user.role == 'admin' %}
                        <span class="badge" style="background: rgba(255,0,255,0.3); color: #ff00ff;">👑 Admin</span>
                        {% elif user.role == 'manager' %}
                        <span class="badge" style="background: rgba(0,255,255,0.3); color: #00ffff;">⚙️ Manager</span>
                        {% else %}
                        <span class="badge" style="background: rgba(255,255,0,0.3); color: #ffff00;">👁️ Viewer</span>
                        {% endif %}
                    </td>
                    <td>
                        {% if user.is_active %}
                        <span class="badge" style="background: rgba(0,255,0,0.3); color: #00ff00;">Активен</span>
                        {% else %}
                        <span class="badge" style="background: rgba(255,0,0,0.3); color: #ff0000;">Заблокирован</span>
                        {% endif %}
                    </td>
                    <td>
                        <a href="{{ url_for('users_edit', id=user.id) }}" class="btn-warning-neon" style="padding: 5px 10px; border-radius: 8px; display: inline-block; text-decoration: none;">
                            <i class="fas fa-edit"></i>
                        </a>
                        {% if user.id != current_user.id %}
                        <form method="POST" action="{{ url_for('users_delete', id=user.id) }}" style="display: inline;" onsubmit="return confirm('Удалить пользователя {{ user.username }}?');">
                            <button type="submit" class="btn-danger-neon" style="padding: 5px 10px; border-radius: 8px; border: none; cursor: pointer;">
                                <i class="fas fa-trash"></i>
                            </button>
                        </form>
                        {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    
    {% if not users %}
    <p style="text-align: center; color: rgba(255,255,255,0.5); padding: 40px;">
        <i class="fas fa-inbox"></i> Нет пользователей
    </p>
    {% endif %}
</div>
{% endblock %}