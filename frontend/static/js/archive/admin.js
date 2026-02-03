import { baseURL } from "./config.js";
import { deleteIcon, insertForm } from "./action.js";

document.addEventListener("DOMContentLoaded", function () {
    function fetchData(url, tableID, endpoint) {
        fetch(url)
            .then(response => response.json())
            .then(data => {
                if (!data.data) {
                    console.error("No data found for", tableID);
                    return;
                }

                let tableBody = document.querySelector(`#${tableID}-table tbody`);
                if (!tableBody) {
                    console.error(`Table body not found for ID: ${tableID}`);
                    return;
                }

                tableBody.innerHTML = ""; // Clear old rows

                data.data.forEach(item => {
                    let row = `
                        <tr id="row-${item.id}">
                            <td>${item.id}</td>
                            <td>${item.name}</td>
                            ${tableID === "yuk_turi" ? `<td>${item.category}</td>` : ""}
                            <td>
                                <i class="fa fa-trash trash-icon" data-id="${item.id}" endpoint="${endpoint}"></i>
                                ${tableID === "yuk_turi" ?
                            `<i class="fa fa-edit edit-icon edit-yuk" data-toggle="modal" data-target="#editYukModal_${item.id}" data-id="${item.id}" endpoint="${endpoint}"></i>
                            <div class="modal fade" id="editYukModal_{{ item.id }}" tabindex="-1" aria-labelledby="editModalLabel" aria-hidden="true">
                            <div class="modal-dialog">
                                <div class="modal-content">
                                <div class="modal-header">
                                    <h5 class="modal-title">Edit Item</h5>
                                    <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                                    <span aria-hidden="true">&times;</span>
                                    </button>
                                </div>
                                <form id="editYukForm">
                                    <div class="modal-body">
                                    <!-- Hidden Field for ID -->
                                    <input type="hidden" id="edit-id" name="id" value="{{ item.id }}">
                            
                                    <!-- Name Input -->
                                    <label for="edit-name">Name:</label>
                                    <input type="text" id="edit-name" name="name" class="form-control" value ="{{ item.name }}">
                            
                                    <!-- Category Dropdown -->
                                    <label for="edit-category" class="mt-2">Category:</label>
                                    <select id="edit-category" name="category" class="form-control">
                                        {% for category in texnika_all.data %}
                                        <option value="{{ category.id }}">{{ category.name }}</option>
                                        {% endfor %}
                                    </select>
                                    </div>
                                    <div class="modal-footer">
                                    <button type="button" class="btn btn-secondary" data-dismiss="modal">Close</button>
                                    <button 
                                        type="button" 
                                        class="btn btn-primary insertYuk" 
                                        id="submitForm" 
                                        data-formdata="editYukForm"
                                        endpoint="/api/yuk_turi"
                                        redirectUrl="/admin">Submit
                                    </button>
                            
                                    </div>
                                </form>
                                </div>
                            </div>
                            </div>` :
                            `<i class="fa fa-edit edit-icon" data-id="${item.id}" endpoint="${endpoint}"></i>`
                        }
                            </td>
                        </tr>`;
                    // console.log(row);
                    tableBody.insertAdjacentHTML("beforeend", row);
                });

                // Select the correct pagination controls
                let wrapper = document.querySelector(`#${tableID}-table`).closest(".table-wrapper-yuk") ||
                    document.querySelector(`#${tableID}-table`).closest(".table-wrapper");
                if (!wrapper) {
                    console.error(`Wrapper not found for table: ${tableID}`);
                    return;
                }

                let currentPageElement = wrapper.querySelector(".current-page");
                let prevButton = wrapper.querySelector(".prev-page");
                let nextButton = wrapper.querySelector(".next-page");

                let currentPage = data.pagination?.current_page ?? 1;
                let prevPage = data.pagination?.prev_page ?? null;
                let nextPage = data.pagination?.next_page ?? null;

                currentPageElement.textContent = currentPage;

                if (prevPage) {
                    prevButton.setAttribute("data-url", prevPage);
                    prevButton.disabled = false;
                } else {
                    prevButton.removeAttribute("data-url");
                    prevButton.disabled = true;
                }

                if (nextPage) {
                    nextButton.setAttribute("data-url", nextPage);
                    nextButton.disabled = false;
                } else {
                    nextButton.removeAttribute("data-url");
                    nextButton.disabled = true;
                }
            })
            .catch(error => console.error("Error fetching data:", error));
    }

    // Attach event listeners for pagination buttons
    document.querySelectorAll(".prev-page, .next-page").forEach(button => {
        button.addEventListener("click", function () {
            let url = this.getAttribute("data-url");
            let table = this.getAttribute("table");
            let endpoint = this.getAttribute("endpoint");

            if (url) {
                console.log(`Fetching: ${url}, Table: ${table}, Endpoint: ${endpoint}`);
                fetchData(url, table, endpoint);
            }
        });
    });

    // Load initial data
    fetchData("/api/texnika?page=1", "texnika", "/api/texnika/");
    fetchData("/api/parametr?page=1", "parametr", "/api/parametr/");
    fetchData("/api/yuk_turi?page=1", "yuk_turi", "/api/yuk_turi/");
});



// admin
// edit for texnika and parametr
function editIcon(target, endpoint) {
    console.log(target);
    console.log(endpoint);

    const endpontArr = ["/api/yuk_turi/", "/api/main_yuk/"]

    const row = target.closest('tr');
    console.log(endpontArr.includes(endpoint));
    if (!row || endpontArr.includes(endpoint)) return; //

    const id = row.querySelector('td:first-child').innerText.trim();
    const nameCell = row.querySelector('td:nth-child(2)');
    const name = nameCell.innerText.trim();

    Swal.fire({
        title: "Edit Item",
        html: `
            <label for="name-edit">Name:</label>
            <input id="name-edit" class="swal2-input" type="text" value="${name}">
        `,
        showCancelButton: true,
        confirmButtonText: "Save",
        preConfirm: () => {
            const newName = document.getElementById('name-edit').value.trim();
            console.log(newName);

            if (!newName) {
                Swal.showValidationMessage("Name cannot be empty");
                return false;
            }
            return { newName };
        }
    }).then((result) => {
        if (result.isConfirmed) {
            fetch(endpoint + id, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nomi: result.value.newName })
            })
                .then(response => response.json())
                .then(data => {
                    if (data.message === "Record updated successfully") {
                        nameCell.innerText = result.value.newName;
                        Swal.fire("Updated!", "Your item has been updated.", "success");
                    } else {
                        Swal.fire("Error!", "Failed to update the item.", "error");
                    }
                })
                .catch(error => {
                    console.error("Update error:", error);
                    Swal.fire("Error!", "An error occurred while updating.", "error");
                });
        }
    });
}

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

        const editButton = event.target.closest('.edit-icon'); // Ensure clicking an edit button

        if (editButton) {
            const endpoint = editButton.getAttribute('endpoint'); // Fix attribute selection
            editIcon(editButton, endpoint);
        }

        const editYuk = event.target.closest('.insertYuk');
        if (editYuk) {
            const formId = editYuk.getAttribute('data-formdata'); // Ensure the correct attribute name
            const endpoint = editYuk.getAttribute('endpoint');
            const redirectUrl = editYuk.getAttribute('redirectUrl');
            const id = editYuk.getAttribute('')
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

// document.getElementById("editYukForm").addEventListener("submit", function(event){
//     event.preventDefault();

//     // console.log(123112233);

//     const formElement = event.target;
//     const formData = new FormData(formElement);
//     const dataObject = {};

//     formData.forEach((value, key) => {
//       dataObject[key] = value;
//       console.log(key, value);

//     });
//     console.log(dataObject.id);
// })

// Will continue with edit yuk turi
document.addEventListener("DOMContentLoaded", function () {
    // Select all edit buttons
    document.querySelectorAll(".edit-icon").forEach(button => {
        console.log(1);

        button.addEventListener("click", function () {

            let userId = this.getAttribute("data-id");

            console.log(userId);

            // let row = document.querySelector(`tr[data-id="${userId}"]`);

            // // Fill modal with current row data
            // document.getElementById("user-id").value = userId;
            // document.getElementById("edit-name").value = row.querySelector(".name").textContent;
            // document.getElementById("edit-email").value = row.querySelector(".email").textContent;
        });
    });

    // Handle form submission
    // document.getElementById("edit-form").addEventListener("submit", function (event) {
    //     event.preventDefault();

    //     let userId = document.getElementById("user-id").value;
    //     let updatedData = {
    //         name: document.getElementById("edit-name").value,
    //         email: document.getElementById("edit-email").value
    //     };

    //     // Fetch API for updating data
    //     fetch(`/api/users/${userId}`, {
    //         method: "PUT",
    //         headers: {
    //             "Content-Type": "application/json"
    //         },
    //         body: JSON.stringify(updatedData)
    //     })
    //     .then(response => response.json())
    //     .then(data => {
    //         if (data.success) {
    //             // Update table row dynamically
    //             let row = document.querySelector(`tr[data-id="${userId}"]`);
    //             row.querySelector(".name").textContent = updatedData.name;
    //             row.querySelector(".email").textContent = updatedData.email;

    //             // Close modal
    //             let modal = new bootstrap.Modal(document.getElementById("editModal"));
    //             modal.hide();
    //         } else {
    //             console.error("Error updating user:", data.message);
    //         }
    //     })
    //     .catch(error => console.error("Fetch error:", error));
    // });
});
