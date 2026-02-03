import { baseURL } from "./config.js";
import { deleteIcon, insertForm } from "./action.js";

$(document).ready(function () {
    $('#get-all-sectors').select2({
        placeholder: "Sektorlar",
        allowClear: true
    });

    // Add tooltips to dropdown options
    $('#get-all-sectors').on('select2:open', function () {
        $('.select2-results__option').each(function () {
            $(this).attr('data-title', $(this).text());
        });
    });
});


document.getElementById("search-faculty").addEventListener("input", function () {
    let query = this.value.toLowerCase();
    let select = document.getElementById("share-faculty");

    for (let i = 0; i < select.options.length; i++) {
        let option = select.options[i];
        let text = option.text.toLowerCase();

        if (text.includes(query) || option.value === "") {
            option.style.display = "block";
        } else {
            option.style.display = "none";
        }
    }
});

$(document).ready(function () {
    var searchInput = $("#search-faculty");
    var clearButton = $("#clear-search");

    // Show clear button when typing
    searchInput.on("input", function () {
        clearButton.toggle($(this).val().length > 0);
    });

    // Clear input when clicking the button
    clearButton.on("click", function () {
        searchInput.val("").trigger("input"); // Clear input
        clearButton.hide(); // Hide button
    });
});


$(document).ready(function () {
    $("#search-faculty").change(function () {  // When department changes

        var selectedValue = $(this).val(); // Get input value (faculty name)

        // Find the matching option in the datalist
        var selectedOption = $("#faculty-list option").filter(function () {
            return $(this).val() === selectedValue;
        });

        var departmentId = selectedOption.attr("data-id"); // Get faculty ID

        console.log("Selected Faculty ID:", departmentId); // Debugging

        if (departmentId) {
            $.ajax({
                url: "/get-speciality",  // Flask endpoint
                type: "GET",
                data: { department_id: departmentId }, // Send faculty ID as a parameter
                success: function (response) {
                    $("#share-speciality").empty(); // Clear previous options
                    $("#share-speciality").append('<option selected disabled>Kafedrani Tanlang</option>');

                    console.log(response); // Debugging
                    // Populate new options
                    $.each(response, function (index, speciality) {
                        $("#share-speciality").append(
                            `<option value="${speciality.id}">${speciality.name}</option>`
                        );
                    });
                },
                error: function (xhr, status, error) {
                    console.error("Error:", error);
                    alert("Failed to load faculties!");
                }
            });

            $.ajax({
                url: "/get-users",  // Flask endpoint
                type: "GET",
                data: { department_id: departmentId }, // Send department ID as a parameter
                success: function (response) {
                    $("#share-user").empty(); // Clear previous options
                    $("#share-user").append('<option selected disabled>Kafedrani Tanlang</option>');
                    console.log(response);
                    // Populate new options
                    $.each(response, function (index, user) {
                        $("#share-user").append(
                            `<option value="${user.id}">${user.name}</option>`
                        );
                    });
                },
                error: function (xhr, status, error) {
                    console.error("Error:", error);
                    alert("Failed to load faculties!");
                }
            });
        }
    });
});


$(document).ready(function () {
    $("#share-speciality").change(function () {  // When department changes
        var departmentId = $(this).val(); // Get selected department ID
        console.log(departmentId);
        if (departmentId) {
            $.ajax({
                url: "/get-users",  // Flask endpoint
                type: "GET",
                data: { department_id: departmentId }, // Send department ID as a parameter
                success: function (response) {
                    $("#share-user").empty(); // Clear previous options
                    $("#share-user").append('<option selected disabled>Kafedrani Tanlang</option>');
                    console.log(response);
                    // Populate new options
                    $.each(response, function (index, user) {
                        $("#share-user").append(
                            `<option value="${user.id}">${user.name}</option>`
                        );
                    });
                },
                error: function (xhr, status, error) {
                    console.error("Error:", error);
                    alert("Failed to load faculties!");
                }
            });
        }
    });
});

let selectedRowId = null;
let fullName, firma, yukTuri, parametr, measurement_1, qoldi, sana; // Declare globally

// When Share button is clicked
document.querySelectorAll(".share-button").forEach(button => {
    button.addEventListener("click", function () {
        selectedRowId = this.closest("tr").id.replace("row-", ""); // Extract ID
        document.getElementById("edit-id").value = selectedRowId; // Store in hidden field

        let row = this.closest("tr");
        let columns = row.getElementsByTagName("td");

        // Store row data in global variables
        fullName = columns[0].innerText.trim();
        firma = columns[1].innerText.trim();
        yukTuri = columns[2].innerText.trim();
        parametr = columns[3].innerText.trim();
        measurement_1 = columns[4].innerText.trim();
        qoldi = columns[5].innerText.trim();
        sana = columns[6].innerText.trim();

    });
});


document.addEventListener("DOMContentLoaded", function () {
    // When Save Changes is clicked
    const berishButton = document.querySelector(".modal-footer .berish");
    berishButton.addEventListener("click", function () {

        if (berishButton) {
            berishButton.addEventListener("click", function () {
                if (!selectedRowId) {
                    alert("No row selected!");
                    return;
                }
                // Your code here
            });
        } else {
            console.error("The .modal-footer .berish element was not found.");
        }

        const facultySelect = document.getElementById("share-faculty");
        const facultyId = facultySelect.value;
        const facultyName = facultySelect.options[facultySelect.selectedIndex].text;

        const specialitySelect = document.getElementById("share-speciality");
        const specialityId = specialitySelect.value;
        const specialityName = specialitySelect.options[specialitySelect.selectedIndex].text;

        const userSelect = document.getElementById("share-user");
        const userId = userSelect.value;
        const userName = userSelect.options[userSelect.selectedIndex].text;


        const measurement_2 = document.getElementById("share-measurement").value;
        const inventar = document.getElementById("share-inventar").value;


        console.log(fullName, firma, yukTuri, parametr, measurement_1, qoldi, sana);

        console.log("Selected Row ID:", selectedRowId);
        console.log("faculty:", facultyName);
        console.log("speciality", specialityName);
        console.log("User Name:", userName);
        console.log("Measurement:", measurement_2);
        console.log("Inventar:", inventar);



        // Send data to backend via AJAX
        fetch(baseURL + "/api/yuk_berilgan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                main_yuk_id: selectedRowId,
                main_user_name: fullName,
                yuk_user_id: userId,
                yuk_user_name: userName,
                faculty_name: facultyName,
                speciality_name: specialityName,
                measurement_1: qoldi,
                measurement_2: measurement_2, // FIXED variable name
                inventar: inventar,
                firma: firma,
                yuk_turi: yukTuri,
                parametr: parametr,
            }),
        })
            .then(response => response.json())
            .then(data => {
                if (data.message === "Record added successfully") {
                    Swal.fire({
                        title: "Success!",
                        text: "Shared successfully!",
                        icon: "success",
                        confirmButtonText: "OK"
                    }).then(() => {
                        location.reload(); // Reload page to reflect changes
                    });
                } else {
                    console.log(data);
                    Swal.fire({
                        title: "Error!",
                        text: `Something went wrong: ${data.message}`,
                        icon: "error",
                        confirmButtonText: "OK"
                    });
                }
            })
            .catch(error => {
                console.error("Error:", error);
                Swal.fire({
                    title: "Error!",
                    text: "An unexpected error occurred. Please try again.",
                    icon: "error",
                    confirmButtonText: "OK"
                });
            });
    });
});


document.addEventListener('DOMContentLoaded', () => {
    document.body.addEventListener('click', function (event) {
        // Delete Button Click
        const trashIcon = event.target.closest('.trash-icon');
        if (trashIcon) {
            const id = trashIcon.getAttribute('data-id');
            const endpoint = trashIcon.getAttribute('endpoint'); // Ensure correct attribute name

            console.log('Data ID:', id);
            console.log('Endpoint:', endpoint);

            if (id) {
                deleteIcon(id, endpoint);
            } else {
                console.error('Data ID is missing.');
            }
            return;
        }

        // Insert Button Click
        const insertButton = event.target.closest('.insert');
        if (insertButton) {
            const formId = insertButton.getAttribute('data-formdata'); // Ensure the correct attribute name
            const endpoint = insertButton.getAttribute('endpoint');
            const redirectUrl = insertButton.getAttribute('redirectUrl');
            console.log('Form ID:', formId);
            console.log('Endpoint:', endpoint);

            if (formId && endpoint) {
                insertForm(formId, endpoint, redirectUrl);
            } else {
                console.error('Form ID or Endpoint is missing.');
            }
            return; // Prevent further event execution
        }

    });
});

document.addEventListener("DOMContentLoaded", function () {
    let selectedId = null; // Store selected ID when modal opens

    // Attach click event to all edit buttons
    document.querySelectorAll(".edit-icon").forEach(button => {
        button.addEventListener("click", function () {
            selectedId = this.getAttribute("data-ids"); // Get ID from clicked button
            console.log("Selected ID:", selectedId);
        });
    });

    // Handle update button click
    document.getElementById("saveChangesMain").addEventListener("click", function () {
        if (!selectedId) {
            Swal.fire({
                icon: "warning",
                title: "No item selected",
                text: "Please select an item before updating!",
            });
            return;
        }

        const users = document.getElementById("edit-user");
        const userID = users.value; // Get selected value
        const userName = users.options[users.selectedIndex].text;
        const yuk = document.getElementById("edit-yuk").value;
        const parametr = document.getElementById("edit-parametr").value;
        const measurement = document.getElementById("edit-measurement").value;
        const qoldi = document.getElementById("edit-qoldi").value;
        const firma = document.getElementById("edit-firma").value;

        const requestData = {
            id: selectedId,
            firma: firma,
            userID: userID,
            userName: userName,
            yuk: yuk,
            parametr: parametr,
            measurement: measurement,
            qoldi: qoldi
        };

        fetch(baseURL + `/api/main_yuk/${selectedId}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(requestData)
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    Swal.fire({
                        icon: "success",
                        title: "Updated Successfully!",
                        text: "The item has been updated.",
                        showConfirmButton: false,
                        timer: 2000
                    }).then(() => {
                        location.reload(); // Reload page to reflect changes
                    });
                } else {
                    Swal.fire({
                        icon: "error",
                        title: "Update Failed",
                        text: data.message || "An unknown error occurred.",
                    });
                }
            })
            .catch(error => {
                Swal.fire({
                    icon: "error",
                    title: "Error",
                    text: "An error occurred while updating. Check console for details.",
                });
                console.error("Update error:", error);
            });
    });
});
