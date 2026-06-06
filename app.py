{% extends "base.html" %}

{% block content %}
<div class="card">
    <div class="card-header">
        <h5><i class="fas fa-umbrella-beach"></i> {% if tour %}Редактировать{% else %}Добавить{% endif %} тур</h5>
    </div>
    <div class="card-body">
        <form method="POST">
            <div class="mb-3">
                <label for="name" class="form-label">Название тура <span class="text-danger">*</span></label>
                <input type="text" class="form-control" id="name" name="name" 
                       value="{{ tour.name if tour else '' }}" required>
            </div>
            
            <div class="mb-3">
                <label for="country_id" class="form-label">Страна <span class="text-danger">*</span></label>
                <select class="form-select" id="country_id" name="country_id" required>
                    <option value="">Выберите страну</option>
                    {% for country in countries %}
                    <option value="{{ country.id }}" {% if tour and tour.country_id == country.id %}selected{% endif %}>
                        {{ country.name }}
                    </option>
                    {% endfor %}
                </select>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="price" class="form-label">Цена (руб.) <span class="text-danger">*</span></label>
                    <input type="number" step="0.01" class="form-control" id="price" name="price" 
                           value="{{ tour.price if tour else '' }}" required>
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="days" class="form-label">Количество дней <span class="text-danger">*</span></label>
                    <input type="number" class="form-control" id="days" name="days" 
                           value="{{ tour.days if tour else '' }}" required>
                </div>
            </div>
            
            <div class="mb-3">
                <label for="description" class="form-label">Описание</label>
                <textarea class="form-control" id="description" name="description" rows="3">{{ tour.description if tour else '' }}</textarea>
            </div>
            
            <button type="submit" class="btn btn-primary">
                <i class="fas fa-save"></i> Сохранить
            </button>
            <a href="{{ url_for('tours_list') }}" class="btn btn-secondary">
                <i class="fas fa-times"></i> Отмена
            </a>
        </form>
    </div>
</div>
{% endblock %}