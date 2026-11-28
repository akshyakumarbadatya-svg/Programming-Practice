//? Types of function ( reusable block of code to perform a specific task ) in javascript:
//? 1.Named function:
//? 2.Anonymous function:
//? 3.Arrow function:



//? 1.Named function:
// function sritam(){   
//     console.log("Welcome to Pyspiders....")
// }
// sritam()



//? 2.anonymous function()
// it is a function without a name and it is used when we want to call the function only once and we dont want to reuse the function again and again. It is also called as function expression. It can be assigned to a variable and can be called using that variable name.

// syntax:
//          function(){
//                  statement
//                  }
//* you can call by assigning a variable.using variable name u can call the function.


// let display = function(){
//     console.log("Hello")
// }
// display()
//? 3.Arrow function
// syntax:
//          (parameter) => {statements}
//          (parameter) => statements

//* example:
// let display= () =>{
//     console.log("Welcome to JavaScript")
// }
// display()


//? Function with default parameter: 
// it is used when we are not passing any value or arg  during the function call,default parameter hleps to store the value if the value is not given.
// default parameter will be having the list priority  
// it must be given from 2nd parameter beacause if u pass the def 1 st parameter if u pass the arg the value will not store in the 2nd parameter it will overwrite dafault parameter ad Nan.
// if u dont pass any default parameter ,and if there are two paramters  during the functiona call if is store only one value for the first parameter then if  u do some artimatic operation we will get the output as Nan(Not a NUmber) 
//* example;
/* function sum(a,b=5){
    console.log(a+b)
 }
sum(12)
sum(12,39)  #51
sum(11)     

 function sum(a,b){
     console.log(a+b)
 }    */
 // ! note: 
    /* !in the above ex the function id been called before defining the fun() and will get the output as expected beacause here we are using function declration so fun() declaration can support hoisting or fun() hoisting can be done using fun() declaration */


    sum(11,12)
    function sum(a,b){
    console.log(a+b)
}
// * in this example  function support hoisting thats why we got output 23
        
 sum(12,10) //ReferenceError: Cannot access 'sum' before initialization
 let sum =(a,b)=>{
     console.log(a+b)
 }  

// ? 4.IIFE  --immediately invoked function expression;
// ? syntax - (parameter)arrow function /+> {statements}
            //  (fun arugument) 
        // automtically calls the function whern the ineterpreter readers to IIFE

//* example:
// ((a,b)=>{
//     console.log(a*b)
// })(12,12)

//* example:
let a=12
let b=13
console.log(a+b) //we need to give semicolon ";" to ending the console

(()=>{
    console.log("hello")
})() //TypeError: console.log(...) is not a function beacause we need to end the console  otherwise it treated as same console. */

//! Q.callback and higer order function and 
//! Q.diff btw callback and higer order function and  example

function day1(){
    console.log('Monday')
}
function day2(){
    console.log('Tuesday')
}
function day3()
{
    console.log('get lost')
}
day1((day2))
 // we can pass as an argument during function call inside function
// inner most fun willbe execute first then the outer most 
//? innermost function is called as call-back function  
//? outermost function is called as higher-ordered function  
day2(day1(day3())) 
day3(day2)   
day3()
