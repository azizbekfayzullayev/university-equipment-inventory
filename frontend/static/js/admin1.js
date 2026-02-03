import { deleteRow, editRow, insertRow } from "./common.js";

$(document).ready(function () {
    // Handle Trash Icon Click
    $('.trash-icon').click(function () {
        console.log("Trash icon clicked");
        handleTrashIconClick(this);
    });

    // Handle Edit Button Click
    $('.edit_btn').click(function () {
        handleEditButtonClick(this);
    });

    // Handle Insert Button Click
    $('.insert-btn').click(function () {
        handleInsertButtonClick(this);
    });

    // Handle Previous Page Button
    $(".prev-page").on("click", function () {
        handlePreviousPageButtonClick(this);
    });

    // Handle Next Page Button
    $(".next-page").on("click", function () {
        handleNextPageButtonClick(this);
    });

    // Fetch Page Data
    function fetchPageData(endpoint, page, table) {
        $.ajax({
            url: `${endpoint}?page=${page}`,
            method: "GET",
            success: function (response) {
                updateTable(response.data, table);
                updatePagination(response.pagination, table);
                attachEventListeners();
            },
            error: function (xhr) {
                console.error("Error fetching data:", xhr.responseText);
            },
        });
    }

    // Update Table Content
    function updateTable(data, table) {
        const tbody = $(`#${table}-table tbody`);
        tbody.empty();

        let tableName = table.charAt(0).toUpperCase() + table.slice(1);
        if (table != "yuk_turi") {
            data.forEach((item) => {
                const row = `
                    <tr id="row${tableName}-${item.id}">
                        <td>${item.id}</td>
                        <td>${item.name}</td>
                        <td>
                            <i class="fa fa-trash trash-icon" data-id="${item.id}" data-rowID="row${tableName}" endpoint="/api/${table}/"></i>
                            <i class="fa fa-edit edit-icon" data-toggle="modal" data-id="${item.id}" data-target="#${table}Modal_${item.id}" endpoint="/api/${table}/"></i>
                        </td>
                    </tr>
                `;
                tbody.append(row);
            });
        } else {
            data.forEach((item) => {
                const row = `
                    !!!HERE!!!
                `;
                tbody.append(row);
            });
        }
    }

    // Update Pagination Buttons
    function updatePagination(pagination, table) {
        const prevButton = $(`.prev-page[table="${table}"]`);
        const nextButton = $(`.next-page[table="${table}"]`);

        prevButton.prop("disabled", !pagination.prev_page);
        nextButton.prop("disabled", !pagination.next_page);

        $(`#${table}-table`).data("current-page", pagination.current_page);
        $(`.current-page[table="${table}"]`).text(pagination.current_page);
    }

    // Attach event listeners for edit and trash icons
    function attachEventListeners() {
        $('.trash-icon').click(function () {
            console.log("Trash icon clicked");
            handleTrashIconClick(this);
        });

        $('.edit_btn').click(function () {
            handleEditButtonClick(this);
        });

        $('.insert-btn').click(function () {
            handleInsertButtonClick(this);
        });
    }

    // Handle Trash Icon Click
    function handleTrashIconClick(icon) {
        let id = $(icon).attr('data-id');
        let endpoint = $(icon).attr('endpoint');
        let rowID = $(icon).attr('data-rowID');

        console.log(endpoint);
        console.log(rowID);

        deleteRow(id, endpoint, rowID);
    }

    // Handle Edit Button Click
    function handleEditButtonClick(button) {
        let id = $(button).attr('data-id');
        let formID = $(button).attr('data-formID');
        let endpoint = $(button).attr('data-endpoint');
        let rowID = $(button).attr('data-rowID');

        console.log(endpoint);
        console.log(rowID);

        editRow(id, formID, endpoint, rowID);
    }

    // Handle Insert Button Click
    function handleInsertButtonClick(button) {
        let formID = $(button).attr('data-formID');
        let endpoint = $(button).attr('data-endpoint');

        insertRow(formID, endpoint);
    }

    // Handle Previous Page Button Click
    function handlePreviousPageButtonClick(button) {
        const table = $(button).attr("table");
        const endpoint = $(button).attr("endpoint");
        const currentPage = parseInt($(`#${table}-table`).data("current-page")) || 1;

        if (currentPage > 1) {
            fetchPageData(endpoint, currentPage - 1, table);
        }
    }

    // Handle Next Page Button Click
    function handleNextPageButtonClick(button) {
        const table = $(button).attr("table");
        const endpoint = $(button).attr("endpoint");
        const currentPage = parseInt($(`#${table}-table`).data("current-page")) || 1;

        fetchPageData(endpoint, currentPage + 1, table);
    }

    // Call attachEventListeners to initially attach the event listeners
    attachEventListeners();
});
