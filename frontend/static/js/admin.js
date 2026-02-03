import { deleteRow, editRow, insertRow, handleNextPageButtonClick, handlePreviousPageButtonClick} from "./common.js";

$(document).ready(function () {

    $(".prev-page").on("click", function () {
        handlePreviousPageButtonClick(this);
    });

    // Handle Next Page Button
    $(".next-page").on("click", function () {
        handleNextPageButtonClick(this);
    });


    $(document).on("click", ".trash-icon", function () {
        let id = $(this).data('id');
        let endpoint = $(this).attr('endpoint');
        let rowID = $(this).data('rowid');

        deleteRow(id, endpoint, rowID);
    });

    $(".insert-btn").click(function () {
        let formID = $(this).attr('data-formID');
        let endpoint = $(this).attr('data-endpoint');

        console.log(formID, endpoint);
        insertRow(formID, endpoint);
    })

    $(document).on("click", ".edit-icon", function () {
        let id = $(this).data('id');
        let endpoint = $(this).data('endpoint');
        console.log(id, endpoint);
        $.ajax({
            url: endpoint + id,
            method: 'GET',
            success: function (response) {
                let data = response.data[0];
                console.log(data);
                if (endpoint === "/api/parametr/") {
                    $('#idParametr').val(id);
                    $('#inputParametr').val(data.name);
                } else if (endpoint === "/api/texnika/") {
                    $('#idTexnika').val(id);
                    $('#inputTexnika').val(data.name);
                } else if (endpoint === "/api/yuk-turi-all/") {
                    console.log("kirdi");
                    $('#idYuk').val(id);
                    $('#inputYuk').val(data.name);
                }
            },
            error: function (error) {
                console.error(error);
            }
        });
    });

    $(".edit-btn").click(function () {
        // console.log(this);
        let idInput = $(this).attr('data-id');
        let id = $(`#${idInput}`).val();
        let endpoint = $(this).attr('data-endpoint');
        let formID = $(this).attr('data-formID');

        console.log(id, endpoint, formID);
        editRow(id, formID, endpoint);
    })


})