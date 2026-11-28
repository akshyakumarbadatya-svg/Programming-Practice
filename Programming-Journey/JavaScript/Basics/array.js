//? Array : Array is a collection of similar or different data types. It is a data structure that can hold multiple values at once. In JavaScript, arrays are dynamic and can grow or shrink in size as needed. They are zero-indexed, meaning the first element is accessed with index 0.
// let Names = ["Razz", "Rohit"node, "Simran", "Babu", "Azzu", "Banita", "Trisha"];
// console.log(Names)
// console.log(Names.length)
//? add Element
// console.log(Names[8])
// Names[8]="Akshya"
// console.log(Names[8])

// ? update element
// Names[0]="Chudamani"
// console.log(``)

// built-in-methods
// ? 1.tostring()

// console.log(Names, typeof Names);
// let convertarr = Names.toString();
// console.log(convertarr, typeof convertarr);

// ?.2.pop() method :
// it removes the last element from an array and returns that element. This method changes the length of the array.

// Names.pop();
// console.log(`pop Method : ${Names}`);

// ? 3.push() method :
// it adds one or more elements to the end of an array and returns the new length of the array. This method changes the length of the array.

// Names.push();
// console.log(`3.push() method : ${Names}`);

//? 4.shift() method

// Names.shift();
// console.log(`4.shift() method : ${Names}`);

//? 5.unshift() method :
// console.log("5.unshift() Method");
// Names.unshift();
//? 6.join() :

// let result = Names.join("-");
// console.log(`Join Method () : ${Names}`);

//? 7.concat()

// let village = ["Talapda", "Khariaguda", "Srirampur"];
// console.log(village.concat(Names, [20, 30, 19]));

// !rest operator: 

// rest operator is used to represent an indefinite number of arguments as an array. It allows us to pass multiple arguments to a function and access them as an array within the function. The rest operator is denoted by three dots (...).

// function sum(...a) {
//   return a;
// }
// console.log(`Rest Opearator : ${sum(100, "Rohit", true)}`);

//! assignment : Spread Operator is used to expand an array or object into individual elements. It allows us to create a new array or object by spreading the elements of an existing array or object. The spread operator is denoted by three dots (...).
// let arr1=["Akshya","Ajaya","Alekha"]
// let arr2=[2,1,3]
// const finalarr=[...arr1,...arr2]
// console.log(`Spread operator : ${finalarr}`)
// ? 8.slice():it removes elements from the array

// let arr1=[12,34,52,23,55,67]
// arr2=arr1.slice(-1,-3)
// console.log(`Slice () : ${arr2}`)


// ? 9.splice(): it removes elements from the array existing array.

// let array=["Bhubneswar",123,"Talapada",761209,"Khariagude",761200]
// const spliced_arr=array.splice(3,5)
// console.log(`Spilce () removes elements from the array existing array : ${spliced_arr}`)

// ? 10.reverse():
// console.log(array)
// const reversed_arr=array.reverse()
// console.log(reversed_arr)

//? 11.map()-it returns the new array and it itearate into the existing array.

let array=["Akshya","Akash","razz"]
for (let i=0; i< array.length; i++){
  console.log(`Using for loop fetch all items ${array[i]}`)
}

let result = array.map((item) =>{
  console.log('using map() : ${item}')
})
console.log(typeof result)
// ? 12.for each()-it will not return the array.
let result1=array.forEach((item)=>{
  console.log(item)
})
console.log(typeof result1)
//? 13.filter()- it will iterate through the array based on condition.

let num=[1,2,3,4,5,6,7,8,9,10,11,12]
let evennum=num.filter((num)=>{
    return num % 2==0
})
console.log(`Even Nums Are : ${evennum}`)
//? 14.reduce() :

fun=summation(12,34,4,6)
console.log(fun)

let sum=num.reduce((acc,curVal)=>{
    return acc + curVal
})

console.log(sum)