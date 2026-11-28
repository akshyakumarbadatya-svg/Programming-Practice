// let a= 15
// let b=29
// console.log('Additon of two Value',a + b)
// console.log(a - b)
// console.log(a * b)
// console.log(a ** b)
// console.log(a / b)
// console.log(a % b)

// let x=5
// console.log(--x)
// console.log(x++)
// console.log(++x)
// console.log(x--)
// console.log(++x)
// console.log(x++)
// console.log(x++)
// console.log(--x)
// console.log(++x)
// console.log(x)

let a=10
let b=20
let c=15
// console.log("Using double Equalsto :")
// console.log(a == c)
// console.log(a === c)
// console.log(a != c)
// console.log(a !== c)
// console.log("Using greterthan and Lessthan :")
// console.log(a < b)
// console.log(a > b)
// console.log("logical and oparator (&&) :")
// console.log(a > b  && b > c)
// console.log(a > b || b > c)
// console.log("Using Lessthan,greaterthan equals-to ")
// console.log(a <=c)
// console.log(c <= b)
// Ternary Operator
console.log("Ternary Operator : \nSyntax----       (Condition) ? True-statement : false_statement")
let age=24
let result=(age > 24) ? "Eligible for Wedding" : "Not Eligible For Wedding"
console.log(` ${age} age pepole's are ${result}`)
// Assignment Operator
// =>.=,+=,-=,/=,%=,*=,**=

// =  : it used to intialize a variable value
// => : it is used to 


// !rest operator: 

// rest operator is used to represent an indefinite number of arguments as an array. It allows us to pass multiple arguments to a function and access them as an array within the function. The rest operator is denoted by three dots (...).

function sum(...a) {
  return a;
}
console.log(`Rest Opearator : ${sum(100, "Rohit", true)}`);

//! assignment : Spread Operator is used to expand an array or object into individual elements. It allows us to create a new array or object by spreading the elements of an existing array or object. The spread operator is denoted by three dots (...).
let arr1=["Akshya","Ajaya","Alekha"]
let arr2=[2,1,3]
const finalarr=[...arr1,...arr2]
console.log(`Spread operator : ${finalarr}`)