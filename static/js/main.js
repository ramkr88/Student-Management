document.addEventListener("DOMContentLoaded", function () {
  const registerForm = document.getElementById("register-form");
  if (registerForm) {
    registerForm.addEventListener("submit", function (e) {
      const password = document.getElementById("id_password");
      const confirm = document.getElementById("id_confirm_password");
      if (password && confirm && password.value !== confirm.value) {
        e.preventDefault();
        alert("Passwords do not match.");
      }
    });
  }
});


