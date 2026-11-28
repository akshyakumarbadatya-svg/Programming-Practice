// console.log("Set Time Out");
setTimeout(() => 
{
    console.log("After 2 sec : Hello Dear User !😊");
    
},2000)

            // setInterval
let num = 5;
let time = setInterval(() => {
    console.log(num++)
    if(num == 8){
        clearInterval(time)
    }
    
}, 1000);
