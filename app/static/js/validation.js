document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('.needs-validation');

    Array.prototype.slice.call(forms).forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });

    // Password Match Check
    const password = document.getElementById("password");
    const confirm_password = document.getElementById("confirm_password");

    function validatePassword(){
        if(password && confirm_password) {
            if(password.value != confirm_password.value) {
                confirm_password.setCustomValidity("Passwords Don't Match");
            } else {
                confirm_password.setCustomValidity('');
            }
        }
    }

    if(password) password.onchange = validatePassword;
    if(confirm_password) confirm_password.onkeyup = validatePassword;
});