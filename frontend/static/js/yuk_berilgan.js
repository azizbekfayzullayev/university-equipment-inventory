import { deleteRow, editRow, insertRow, handleNextPageButtonClick, handlePreviousPageButtonClick } from "./common.js";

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

        console.log(endpoint);
        console.log(rowID);

        deleteRow(id, endpoint, rowID)
    });
})