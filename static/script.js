
// Confirm before deleting student

function confirmDelete() {
    return confirm("Are you sure you want to delete this student?");
}


// Automatically close alerts after 4 seconds

document.addEventListener("DOMContentLoaded", function () {

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            const closeButton = alert.querySelector(".btn-close");

            if (closeButton) {
                closeButton.click();
            }

        }, 4000);

    });

});
