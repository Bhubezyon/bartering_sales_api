INSTALLED_APPS = [
    'django.contrib.admin',
    'rest_framework',
    'sales',
    'posts',
]

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
}