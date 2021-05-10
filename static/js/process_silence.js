$(".sample-button").click(function (){
    $.ajax({
        url: '',
        type: 'POST',
        data: {
            "image_sample":$(this).val()
        },
        cache: false,
        success: function (result){
            //alert(result.score);
            relt = '得分：'+ result.score + '<br />通过：' + result.passed
            exp = result.explain
            document.getElementById("test_explain").innerHTML=relt;
            document.getElementById("test_result").innerHTML=exp;

        },
        error: function (xhr){
            alert(xhr);
        }
    })

    return false;
});