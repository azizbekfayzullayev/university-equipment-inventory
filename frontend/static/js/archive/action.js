import { baseURL } from "./config.js";

export function deleteIcon(id, endpoint) {

    console.log("deleteIcon work initialized...");
    
    Swal.fire({
        title: "Are you sure?",
        text: "You won't be able to revert this!",
        icon: "warning",
        showCancelButton: true,
        confirmButtonColor: "#d33",
        cancelButtonColor: "#3085d6",
        confirmButtonText: "Yes, delete it!"
    }).then((result) => {
        if (result.isConfirmed) {
            fetch(baseURL + endpoint + id, {
                method: "DELETE",
                headers: {
                    "Content-Type": "application/json",
                },
            })
                .then(response => response.json())
                .then(data => {
                    if (data.message === "Record deleted successfully") {
                        Swal.fire("Deleted!", "Your item has been deleted.", "success");
                        const row = document.getElementById(`row-${id}`);
                        if (row) {
                            row.remove(); // Remove the row from the table if it exists
                        }
                        location.reload(); // Reload page to reflect changes
                    } else {
                        Swal.fire("Error!", "Failed to delete the item.", "error");
                    }
                })
                .catch(error => {
                    console.error("Error:", error);
                    Swal.fire("Error!", "An error occurred while deleting.", "error");
                });
        }
    });
}


export function insertForm(formId, endpoint, redirectUrl) {
    const formElement = document.getElementById(formId);
    // console.log(formId);
    // console.log(endpoint);
    // console.log(redirectUrl);
    console.log("insertForm func initialized");
    if (!formElement) {
        console.error(`Form with ID "${formId}" not found.`);
        return;
    }

    const formData = new FormData(formElement);
    const dataObject = {};
    formData.forEach((value, key) => {
        dataObject[key] = value;
    });

    fetch(baseURL + endpoint, {
        method: "POST",
        body: JSON.stringify(dataObject),
        headers: {
            "Content-Type": "application/json"
        }
    })
        .then(response => response.json())
        .then(data => {
            Swal.fire({
                title: "Success!",
                text: "Data has been successfully submitted.",
                icon: "success",
                confirmButtonText: "OK"
            }).then(() => {
                window.location.href = redirectUrl;  // Redirect after success
            });
        })
        .catch(error => {
            console.error("Error:", error);
            Swal.fire({
                title: "Error!",
                text: "An error occurred while submitting the form. Please try again.",
                icon: "error",
                confirmButtonText: "OK"
            });
        });
}


export function editForm(formId, endpoint, redirectUrl, id) {
    const formElement = document.getElementById(formId);
    // console.log(formId);
    // console.log(endpoint);
    // console.log(redirectUrl);
    console.log("insertForm func initialized");
    if (!formElement) {
        console.error(`Form with ID "${formId}" not found.`);
        return;
    }

    const formData = new FormData(formElement);
    const dataObject = {};
    formData.forEach((value, key) => {
        dataObject[key] = value;
    });

    console.log(formData);
    
    // fetch(baseURL + endpoint + id, {
    //     method: "PUT",
    //     body: JSON.stringify(dataObject),
    //     headers: {
    //         "Content-Type": "application/json"
    //     }
    // })
    //     .then(response => response.json())
    //     .then(data => {
    //         Swal.fire({
    //             title: "Success!",
    //             text: "Data has been successfully submitted.",
    //             icon: "success",
    //             confirmButtonText: "OK"
    //         }).then(() => {
    //             window.location.href = redirectUrl;  // Redirect after success
    //         });
    //     })
    //     .catch(error => {
    //         console.error("Error:", error);
    //         Swal.fire({
    //             title: "Error!",
    //             text: "An error occurred while submitting the form. Please try again.",
    //             icon: "error",
    //             confirmButtonText: "OK"
    //         });
    //     });
}
