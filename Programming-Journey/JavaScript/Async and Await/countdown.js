let input = require('prompt-sync')();
let num = input("Enter U num to start count down: ")
let id=setInterval(()=>{
    console.log(num);
    
if(num ===0 ){
    clearInterval(id)
    console.log("Times up!");
    
}
num--;
},1000)
