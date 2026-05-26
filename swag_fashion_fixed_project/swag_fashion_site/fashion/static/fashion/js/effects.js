document.addEventListener('DOMContentLoaded', function () {
    const button = document.getElementById('sendButton');
    const form = document.getElementById('feedbackForm');

    if (button) {
        button.addEventListener('mouseenter', function () {
            button.style.backgroundColor = '#b18cff';
            button.style.color = '#ffffff';
        });

        button.addEventListener('mouseleave', function () {
            button.style.backgroundColor = '';
            button.style.color = '';
        });
    }

    if (form) {
        const fields = form.querySelectorAll('input, textarea, select');

        fields.forEach(function (field) {
            field.addEventListener('mouseenter', function () {
                field.style.backgroundColor = '#f2ecff';
            });

            field.addEventListener('mouseleave', function () {
                field.style.backgroundColor = '';
            });

            field.addEventListener('focus', function () {
                field.style.borderColor = '#8b6bb3';
            });

            field.addEventListener('blur', function () {
                field.style.borderColor = '';
            });
        });
    }
});
