import { deleteRow, editRow, insertRow, handleNextPageButtonClick, handlePreviousPageButtonClick} from "./common.js";

$(document).ready(function () {

    $(".prev-page").on("click", function () {
        handlePreviousPageButtonClick(this);
    });

    $(".next-page").on("click", function () {
        handleNextPageButtonClick(this);
    });

    $(document).on("click", ".trash-icon", function () {

        let id = $(this).attr('data-id')
        let endpoint = $(this).attr('endpoint')
        let rowID = $(this).attr('data-rowID')

        deleteRow(id, endpoint, rowID);
    });

    $(document).on("click", ".edit-icon", function () {
        // console.log(this);
        let id = $(this).attr('data-id');
        let endpoint = $(this).attr('data-endpoint');
        console.log(id, endpoint);

        $.ajax({
            url: endpoint + id, // Example API
            method: 'GET',
            success: function (response) {

                console.log(response[0]);
                let data = response[0];

                $("#idMain").val(id);
                $("#edit-name").val(data.name);
                $("#edit-firma").val(data.firma);
                $("#edit-measurement").val(data.measurement);
                $("#edit-qoldi").val(data.qoldi);

            },
            error: function (error) {
                console.error(error);
            }
        });
    })

    $('.edit_btn').click(function () {

        let idInput = $(this).attr('data-id');
        console.log(idInput);
        let id = $(`#${idInput}`).val();
        let endpoint = $(this).attr('data-endpoint');
        let formID = $(this).attr('data-formID');


        console.log(id, endpoint, formID);
        editRow(id, formID, endpoint);

    });

    $('.insert-btn').click(function () {

        let formID = $(this).attr('data-formID');
        let endpoint = $(this).attr('data-endpoint');

        insertRow(formID, endpoint)

    })

    $(document).on("click", ".share-button", function () {

        // console.log(this);
        let id = $(this).attr('data-id');
        let endpoint = $(this).attr('data-endpoint');
        console.log(id, endpoint);

        $.ajax({
            url: endpoint + id, // Example API
            method: 'GET',
            success: function (response) {

                console.log(response[0]);
                let data = response[0];

                $("#main_yuk_id").val(id);
                $("#main_user_name").val(data.name);
                $("#measurement_1").val(data.qoldi);
                $("#firma").val(data.firma);
                $("#yuk_turi").val(data.yuk_turi);
                $("#parametr").val(data.parametr);

            },
            error: function (error) {
                console.error(error);
            }
        });

    })

    $("#sector-input").on("input", function () {
        $("#clear-sector").toggle($(this).val().length > 0);
    });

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