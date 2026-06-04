def validate_task(task):
    errors = {}

    if not task.description:
        errors['description'] = 'Описание не должно быть пустым!'
    elif len(task.description) > 20:
        errors['description'] = 'Описание не должно превышать 20 символов!'

    return errors