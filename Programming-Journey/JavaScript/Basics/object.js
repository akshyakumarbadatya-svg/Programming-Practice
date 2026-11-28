//  let PersonalDetails=
// {   Name: "Akshya",
//     Age:24,
//     Contact_No:8249945707,
//     status: "Singlee"
// }
// console.log(`${PersonalDetails.Name}`)
// console.log(PersonalDetails['Name'])
// console.log(PersonalDetails,typeof PersonalDetails)
// // update
// PersonalDetails.email="akshyakumarbadatya@gmail.com"
// // console.log(PersonalDetails)

// PersonalDetails.status="Single"
// console.log('d',PersonalDetails)


// // delete
// delete PersonalDetails.status
// console.log('app',PersonalDetails.status)

// // Access from a objeect
// console.log('ajj',PersonalDetails)


// // Object.adres

// // with string interpulation

// console.log(`My Name is ${PersonalDetails.Name} My Contact No is : ${PersonalDetails.Contact_No}`)

// let details={
//     student1:{
//     name:"Raaz",
//     Adreess:["S.nuagan","Jhilimili sahi",32],
//     Phn_no:["+91 7878723484","+91 4523480493"]
// },
//     student2:{
//     name:"Akshya",
//     Adreess:["Talapda","Road sahi",13],
//     Phn_no:["+91 7878723484","+91 4523480493"]
// }

// }
// console.log(`this is ${details.student1.name}s this is the sahi ${details.student1.Adreess[2]}`)

// // ! Built in function -
// // ? 1.keys():
// console.log('a',Object.keys(details))
// // ? 2.value()
// console.log(Object.values(details))
// // ? 3.entire ()-Key + values
// console.log(Object.entries(details))
// // ? 4.assign():
// let mock={
//     Pthon:"*",
//     Oracle_SQL: "*",
//     Webtech:"1"
// } 
// let updated =Object.assign(PersonalDetails,mock,details)
// console.log(`Updated Object : ${updated}`)
// // ? 5.Seal():Prevents from adding and deleting the items 
// res=Object.seal(mock)
// console.log(`Seal () : ${res}`)

// // ? 6.freeze(): prevents from adding,deleting and updating (modifying the items)

// Object.freeze(mock)

// mock.Django="**"
// console.log(mock)

// delete mock.Django
// console.log(mock)

// mock.Django="**"
// console.log(mock)

// mock.Webtech="1"
// console.log(mock)


// //! Object.getOwnPropertyDescriptor()

// // const obj= {property1:2}

// // d=Object.getOwnPropertyDescriptor(obj,'property1')
// // console.log(d.value);
// // console.log(d.writable);
// // console.log(d.enumerable);
// // console.log(d.configurable);

// // const adress={
// //     village:"Talapda",
// //     city:"Bhubaneswar",
// //     state:"Odisha",
// //     country:"India"
// // }
// // for (const [key, value] of Object.entries(adress)) {
// //     console.log(`${key}: ${value}`);
// // }
let user ={}
let add ={}

Object.defineProperty(user,"name",{
    value : ["Akshya","Rajj"],
    village : "talapada",
    writable : true,
    enumerable : true,
    configurable : true

})
console.log(user.name)

