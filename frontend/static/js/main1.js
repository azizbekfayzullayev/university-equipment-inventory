import { deleteRow, editRow, insertRow } from "./common.js";

$(document).ready(function () {

    $('.trash-icon').click(function () {

        let id = $(this).attr('data-id')
        let endpoint = $(this).attr('endpoint')
        let rowID = $(this).attr('data-rowID')

        console.log(endpoint);
        console.log(rowID);

        deleteRow(id, endpoint, rowID)
    });


    $('.edit_btn').click(function () {

        let id = $(this).attr('data-id');
        let formID = $(this).attr('data-formID');
        let endpoint = $(this).attr('data-endpoint');
        let rowID = $(this).attr('data-rowID')


        console.log(id);
        console.log(endpoint);
        console.log(rowID);
        console.log(formID);

        editRow(id, formID, endpoint, rowID)

    });

    $('.insert-btn').click(function () {

        let formID = $(this).attr('data-formID');
        let endpoint = $(this).attr('data-endpoint');

        insertRow(formID, endpoint)

    })


    $("#sector-input").on("input", function () {
        $("#clear-sector").toggle($(this).val().length > 0);
    });

    // Clear input field on button click
    $("#clear-sector").on("click", function () {
        $("#sector-input").val(""); // Clear input
        $(this).hide(); // Hide clear button
    });


    $("#sector-input").on("input", function () {
        var inputVal = $(this).val();
        var selectedOption = document.querySelector(`#get-all-sectors option[value="${inputVal}"]`);
        console.log(inputVal);
        if (selectedOption) {
            var sectorID = selectedOption.getAttribute("data-id");
            console.log(sectorID); // Debugging

            if (sectorID) {
                $.ajax({
                    url: "/get-users",  // Flask endpoint
                    type: "GET",
                    data: { department_id: sectorID }, // Send department ID as a parameter
                    success: function (response) {
                        $("#share-user").empty(); // Clear previous options
                        $("#share-user").append('<option selected disabled>Xodimni tanlang!</option>');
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
        }
    });


});