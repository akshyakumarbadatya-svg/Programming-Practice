// ! String Methods
// ? 1. toUppercase()
//  let Name="Ramesh"
//  console.log(`toUppercase() : ${Name.toUpperCase()}`)
 // ? 2. toLowercase()
//  let a_name="Akshya"
//  console.log(a_name.toLowerCase())
//  console.log(`toLowercase() : ${a_name.toLowerCase()}`)
// ? 3.length()
// console.log(`length of The String : ${a_name.length}')
// ? 4.slice()
// ? 5.replace()
// console.log(a_name.replace("Akshya","Ajaya"))

// ? 6.concat()

// console.log(`Concat() : ${Name.concat(a_name)}`)
// ? 7.trimStart()
// ? 8.trimEnd()

// ? 10.split ()-it will return the array[] of string elements
// let personal="My Name Is Seelam Rohit i'm 24 years old"
// console.log(personal.split(" ",3))
// console.log(personal.split("'",2))
// console.log(personal.split("#",5)) //[ "My Name Is Seelam Rohit i'm 24 years old" ]

// * If the Specified Separator Is not Present In the array it returns Exact Array As an output.

// ? 11.padstar(length,fillchar)

let insti="pyspider"
console.log(insti.padEnd("9","@"))


const input=require("prompt-sync")({sigint:true})
let MOb_num=input("Enter Your Mobile number : ")
// let Ex_num=MOb_num.slice(-4)
// let Final=Ex_num.padStart("10","*")
// console.log(`OTP has been Sucessfully sent ${Final} Num`)

// ! optimized Way
res=MOb_num.slice(-4).padStart("10","*")
console.log(`OTP has been sent to ${res} num`)

// ? 13.indexOf() - reuturns the index number of specified character 
// ? 14.charAt() -  -Returns the character which present at specified index
// ? 15.charCodeAt() - Returns the ASCII Value of Charcter Which is present at Specified index

