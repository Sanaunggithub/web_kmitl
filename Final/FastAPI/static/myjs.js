function myFunction(){
    let text;
    if(confirm("Do you want to contiune\nChoose Ok/Cancel") == true){
        text = "You pressed Ok!"
    } else {
        text = "You pressed cancel"
    }

    document.getElementById('response').innerHTML = text
}