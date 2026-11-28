/* if else :*/
    // let age=17
    // if (age >= 18){
    //     console.log("Eligible for Vote")
    // } else{
    //     console.log("Not eligible for Vote")
    // }


    // number is +ve ,-ve ,0

    
    // 1.to input from user we need to install prompt package :  npm i prompt-sync
    // 2.we have to define prompt function:  require ("Prompt-Sync"{Sigint:true})

    // signint-signal interputation
// 
// let num= parseFloat(prompt("Enter A Num :"))
// let num= Number(prompt("Enter A Num :"))
// let num= parseInt(prompt("Enter A Num :"))
// let num= parsefloat(prompt("Enter A Num :"))

// if (typeof num==="string"){
//     console.log(`${num} ,${typeof num}`)
//     // console.log(`${num} it is not a num`)
// }
// else if (num>0){
//     console.log(`${num} is positive num`)
// } else if (num < 0){
//     console.log(`${num} is negative`)
// }
// else {
//     console.log(`${num} is Zero`)
// }

/* 1.To check weather the number is even or odd */

// const prompt=require("prompt-sync")({sigint:true})
// let num=(prompt("Enter A num: "))
// if (parseFloat(num%2==0)){
//     console.log(`${num} is Even `)
// } else{
// console.log(`${num} is odd`)
// }

// 2.WAJP to check a number is divisible by and input 
// 3.to find greatest num form 3 num

// 4.to check the no is +even +odd
// 5.to calculate a shopping discount based on the purchase discount
// 6.to check wether the given num is 1,2,3 digit

// const prompt=require("prompt-sync")({sigint:true})
// let num=Number(prompt("Enter a Num: "))
// if (num >= 10 && num <= 99)
// {
//     console.log(`${num} is 2 Digit Num.`)

// else if (10 <= num && 99<=num){
//     console.log(`${num} is Two Digit num.`)
// }
// else if (num >= 100 && num  <= 999)
// else if (100 <= num  <= 999 && -999 <= num <= 100){
//     console.log(`${num} is 3 digit Number`)
// }
// else{
//     console.log(`${num} is not 1,2,3 Digit Num`)
// }



// -----divisible by 5,10 using nested if -----

// if (num % 5=== 0){
//     if(num % 10 ===0){
//         console.log(`${num} is Divisible by Both 5 and 10`)
//     }
//     else{
//         console.log(`${num} is 5 but not 10`)
//     }
// }
// else{

//   console.log(`${num} is not divisible by both 5 and 10`)
// }

/* Switch case */

// switch (num){
//     case 1:
//         console.log(`${num} its Monday`)
//         break;
//     case 2:
//         console.log(`${num} its Tuesday`)
//         braek;
//     case 3 :
//         console.log(`${num} its Wednesday`)
//     default:
//         console.log(`${num} is not a day`)
// }


// ---Assignment :

// 1.WAJP to check wheather a no is +ve or -ve if it is +ve check Wheather it is even or odd.

// if (num>0){
//     console.log(`${num} is a Positive Number`)
//     if(parseFloat(num%2==0)){
//         console.log(`${num} is Even`)
//     }
//     else{
//         console.log(`${num} is Odd`)
//     }
// }

// else {
//     console.log(`${num} is a Negative Number`)
// }

/* 2.WAJP to check wheather a person is eligible for vote if eligible ,check is the person is senior citizen if the person is sc check the person is Uncle or Aunty.*/

//  const input=require("prompt-sync")({sigint:true})
//  let age=Number(input("Enter Your Age :")) 
// if (age >= 18){
//     console.log(`${age} Years People Eligible For Vote`)
//     if (age >= 60){
//         console.log(`${age} Years People's are Senior Citizen `)
//     }
//     let gender=+input("Enter Your gender :1.Male\n2.Female\n3.others : \n")
//     switch (gender){
//         case 1:
//             console.log(`The Senior Citizen is Uncle`)
//             break;
//         case 2:
//             console.log("The Senior Citizen person is Aunty" )
//             break;
//         default:
//             console.log("Neither Uncle Nor Aunty")
//     }    
// }
// else{
//     console.log(`${age} Years People Not Eligible For Vote`)
// }

/*3. WAJP to check a student pass has pass chechk the student has scored distinction mark */
// let studentdetails={
//         "Razz": 329,
//         "Akshya": 294,
//         "Chandan": 296,
//         "Ramesh": 284,
//         "Himanshu":364
//      }
// const input=require("prompt-sync")({sigint:true})
// let name=input("Enter Student Name : ")
// if (studentdetails{})


// 4.WAJP to check a person is eligible for dL if eligible check the person owns the the DL or not.
// WAP  for a ATM 1st check the PIN is correct check the account has sufficient balanace for withdraw.