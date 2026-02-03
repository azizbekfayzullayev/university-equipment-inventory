


// export function deleteRow(id, endpoint, rowID) {
//     console.log(id);
//     console.log(endpoint);

//     if (!confirm("Are you sure you want to delete this item?")) return;

//     $.ajax({
//         url: endpoint + id,
//         type: "DELETE",
//         success: function (response) {
//             console.log("Deleted:", response);
//             alert("Item deleted successfully!");

//             location.reload();

//         },
//         error: function (xhr, status, error) {
//             console.error("Delete failed:", error);
//             alert("Delete failed! Check console for details.");
//         }
//     });
// }

// Make sure to include SweetAlert2 in your HTML:
// <script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>

export function deleteRow(id, endpoint, rowID) {
    console.log(id);
    console.log(endpoint);

    Swal.fire({
        title: 'Are you sure?',
        text: "You won't be able to undo this!",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#d33',
        cancelButtonColor: '#3085d6',
        confirmButtonText: 'Yes, delete it!'
    }).then((result) => {
        if (result.isConfirmed) {
            $.ajax({
                url: endpoint + id,
                type: "DELETE",
                success: function (response) {
                    console.log("Deleted:", response);

                    Swal.fire({
                        title: 'Deleted!',
                        text: 'Item has been deleted.',
                        icon: 'success',
                        timer: 1500,
                        showConfirmButton: false
                    });

                    setTimeout(() => location.reload(), 1600);

                },
                error: function (xhr, status, error) {
                    console.error("Delete failed:", error);

                    Swal.fire({
                        title: 'Error!',
                        text: 'Delete failed! Check console for details.',
                        icon: 'error'
                    });
                }
            });
        }
    });
}


// export function editRow(id, formID, endpoint) {

//     let form = $(`#${formID}`);

//     if (!form.length) {
//         console.log("Form not found!");
//         return;
//     }

//     const dataObject = {};

//     const formData = new FormData(form[0]);
//     formData.forEach((value, key) => {
//         dataObject[key] = value;
//     });

//     console.log("Form Data as Object:", dataObject); // Debugging
//     console.log(endpoint);

//     $.ajax({
//         url: endpoint + id,  // Correct URL syntax
//         type: "PUT",
//         contentType: "application/json",
//         data: JSON.stringify(dataObject),
//         success: function (response) {
//             console.log(response)
//             alert("Data updated successfully!");

//             location.reload();

//         },
//         error: function (xhr, status, error) {
//             console.error("Update failed:", error);
//         }
//     });
// }

// Make sure SweetAlert2 is included in your HTML:
// <script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>

export function editRow(id, formID, endpoint) {

    let form = $(`#${formID}`);

    if (!form.length) {
        console.log("Form not found!");
        return;
    }

    const dataObject = {};

    const formData = new FormData(form[0]);
    formData.forEach((value, key) => {
        dataObject[key] = value;
    });

    console.log("Form Data as Object:", dataObject); // Debugging
    console.log(endpoint);

    $.ajax({
        url: endpoint + id,  // Correct URL syntax
        type: "PUT",
        contentType: "application/json",
        data: JSON.stringify(dataObject),
        success: function (response) {
            console.log(response);

            Swal.fire({
                title: 'Success!',
                text: 'Data updated successfully!',
                icon: 'success',
                timer: 1500,
                showConfirmButton: false
            });

            setTimeout(() => location.reload(), 1600);
        },
        error: function (xhr, status, error) {
            console.error("Update failed:", error);

            Swal.fire({
                title: 'Error!',
                text: 'Update failed. Check console for details.',
                icon: 'error'
            });
        }
    });
}


// export function insertRow(formID, endpoint) {
//     let form = $(`#${formID}`);
//     console.log("Form ID:", formID);
//     console.log("Form Element:", form[0]);

//     if (!form.length) {
//         console.log("Form not found!");
//         return;
//     }

//     console.log("ID field:", $('#newInput').val());

//     const dataObject = {};
//     const formData = new FormData(form[0]);

//     formData.forEach((value, key) => {
//         dataObject[key] = value;
//     });

//     console.log("Form Data as Object:", dataObject);

//     $.ajax({
//         url: endpoint,
//         type: "POST",
//         contentType: "application/json",
//         data: JSON.stringify(dataObject),
//         success: function (response) {
//             console.log("Insert Response:", response);
//             alert("Data inserted successfully!");
//             location.reload();
//         },
//         error: function (xhr, status, error) {
//             console.error("Insert failed:", error);
//         }
//     });
// }

export function insertRow(formID, endpoint) {
    let form = $(`#${formID}`);
    console.log("Form ID:", formID);
    console.log("Form Element:", form[0]);

    if (!form.length) {
        console.log("Form not found!");
        return;
    }

    console.log("ID field:", $('#newInput').val());

    const dataObject = {};
    const formData = new FormData(form[0]);

    formData.forEach((value, key) => {
        dataObject[key] = value;
    });

    console.log("Form Data as Object:", dataObject);

    $.ajax({
        url: endpoint,
        type: "POST",
        contentType: "application/json",
        data: JSON.stringify(dataObject),
        success: function (response) {
            console.log("Insert Response:", response);
            Swal.fire({
                title: 'Success!',
                text: 'Data Inserted successfully!',
                icon: 'success',
                timer: 1500,
                showConfirmButton: false
            });

            setTimeout(() => location.reload(), 1600);
        },
        error: function (xhr, status, error) {
            console.error("Insert failed:", error);

            Swal.fire({
                title: 'Error!',
                text: 'Insert failed. Check console for details.',
                icon: 'error'
            });

        }
    });
}

export function handlePreviousPageButtonClick(button) {
    const table = $(button).attr("table");
    const endpoint = $(button).attr("endpoint");
    const currentPage = parseInt($(`#${table}-table`).data("current-page")) || 1;

    console.log(table, endpoint, currentPage);

    if (currentPage > 1) {
        fetchPageData(endpoint, currentPage - 1, table);
    }
}

export function handleNextPageButtonClick(button) {
    const table = $(button).attr("table");
    const endpoint = $(button).attr("endpoint");
    const currentPage = parseInt($(`#${table}-table`).data("current-page")) || 1;
    console.log($(`#${table}-table`).data("current-page"));
    console.log(table, endpoint, currentPage);

    fetchPageData(endpoint, currentPage + 1, table);
}

function fetchPageData(endpoint, page, table) {
    $.ajax({
        url: `${endpoint}?page=${page}`,
        method: "GET",
        success: function (response) {
            console.log(response.data);
            updateTable(response.data, table);
            updatePagination(response.pagination, table);
        },
        error: function (xhr) {
            console.error("Error fetching data:", xhr.responseText);
        },
    });
}


function updateTable(data, table) {
    const tbody = $(`#${table}-table tbody`);
    tbody.empty();

    let tableName = table.charAt(0).toUpperCase() + table.slice(1);
    if (table == "parametr" || table == "texnika") {
        data.forEach((item) => {
            const row = `
                <tr id="row${tableName}-${item.id}">
                    <td>${item.id}</td>
                    <td>${item.name}</td>
                    <td>
                        <i 
                            class="fa fa-trash trash-icon" 
                            data-id="${item.id}" 
                            data-rowID="row${tableName}" 
                            endpoint="/api/${table}/">
                            </i>
                        <i 
                            class="fa fa-edit edit-icon" 
                            data-id="${item.id}" 
                            data-rowID="row${tableName}"
                            data-formID="${table}Form"
                            data-endpoint="/api/${table}/"
                            data-toggle="modal" 
                            data-target="#${table}Modal" 
                            >
                            </i>
                    </td>
                </tr>
            `;
            tbody.append(row);
        });
    }
    else if (table == "yuk_turi") {
        data.forEach((item) => {
            const row = `
                <tr id="rowYuk-${item.id}">
                    <td>${item.id}</td>
                    <td>${item.name}</td>
                    <td>${item.category}</td>
                    <td>
                        <i class="fa fa-trash trash-icon" 
                        data-id="${item.id}" 
                        data-rowID="rowYuk" 
                        endpoint="/api/yuk_turi/"></i>
                        <i 
                        class="fa fa-edit edit-icon"
                        data-id="${item.id}"
                        data-rowID="rowYuk"
                        data-formID="yukForm" 
                        data-endpoint="/api/yuk-turi-all/"
                        data-toggle="modal" 
                        data-target="#editYukModal">
                        </i>
                    </td>
                </tr>
            `;
            tbody.append(row);
        });
    }
    else if (table == "main_yuk") {
        data.forEach((item) => {
            const row = `
                <tr id="rowMain-${item.id}">
                <td>${item.name}</td>
                <td>${item.firma}</td>
                <td>${item.yuk_turi}</td>
                <td>${item.parametr}</td>
                <td>${item.measurement}</td>
                <td>${item.qoldi}</td>
                <td>${item.sana}</td>
                <td class="text-center">
                <div class="action-icons" style="margin-left: -50px;">
                    <i class="fa fa-trash trash-icon" data-id="${item.id}" endpoint="/api/main_yuk/"
                    data-rowID="rowMain"></i>
                    <i 
                    class="fa fa-edit edit-icon" 
                    data-id="${item.id}" 
                    data-rowID="rowMain" 
                    data-formID="editMainForm"
                    data-endpoint="/api/main_yuk_all/" 
                    data-toggle="modal" 
                    data-target="#editMainModal">
                    </i>
                </div>
                </td>
                <td class="text-center">
                <button 
                    class="share-button" 
                    data-id="${item.id}"
                    data-formID="shareForm"
                    data-endpoint="/api/main_yuk_all/"
                    data-toggle="modal" 
                    data-target="#shareModal">
                    <i class="fa fa-share share-icon"></i>Share
                </button>
                </td>
            </tr>`;
            tbody.append(row);
        });
    }
    else if (table == "yuk_berilgan") {
        data.forEach((item) => {
            const row = `
                <tr id="rowYuk-${item.id}" class="text-center">
                    <td>${item.name}</td>
                    <td>${item.name_kimga}</td>
                    <td>${item.deparmentJSON.yuk_turi}</td>
                    <td>${item.deparmentJSON.parametr}</td>
                    <td>${item.measurement_berdi}</td>
                    <td>${item.deparmentJSON.firma}</td>
                    <td>${item.inventar_number}</td>
                    <td>${item.sana}</td>
                    <td>
                        <div class="action-icons">
                        <i class="fa fa-trash trash-icon" data-id="${item.id}" endpoint="/api/yuk_berilgan/"
                            data-rowID="rowYuk" title="Delete"></i>

                        </div>
                    </td>
                </tr>`;
            tbody.append(row);
        });
    }
}

function updatePagination(pagination, table) {
    const prevButton = $(`.prev-page[table="${table}"]`);
    const nextButton = $(`.next-page[table="${table}"]`);

    prevButton.prop("disabled", !pagination.prev_page);
    nextButton.prop("disabled", !pagination.next_page);

    console.log(table);
    $(`#${table}-table`).data("current-page", pagination.current_page);
    $(`.current-page-${table}`).text(pagination.current_page);
    console.log(table);
}

