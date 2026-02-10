// //console.log('Hello');
// //console.log('I like Pizza');

// //window.alert('This is an alert');
// //This is  a comment


// //document.getElementById('myH1').textContent = "Coding is cool";
// //document.getElementById('myP').textContent = "hey Hommie"

// // JAVASCRIPT VARIABLES
// let x;
// x=150;
// console.log(x);
// let y = 22;

// console.log(x+y);

// let age = 25;
// let price = 11.33;
// let gpa = 2.11;
// let favoriteFood = "Pizza";
// let fullName = "Wirsiy";
// let online= true;
// let forSale = true;
// let isStudent = false;

// console.log(typeof age);
// console.log(`You are now ${age} years old`);
// console.log(`You like ${favoriteFood}`);
// console.log(`bro is online: ${online}`);
// console.log(`Is this car for sale: ${forSale}`)
// console.log(`Enroled: ${isStudent}`)
// console.log (`My full name is ${fullName}`)
// //Single quotes (') and double quotes (") don't interpret ${} variables
// //Backticks (`) are needed for template literals to work with ${variable} syntax


// // RECEIVE USER INPUT FROM HTML FIELD BOX
// document.getElementById("p1").textContent = (`Your name is ${fullName}`);
// document.getElementById("p2").textContent = (`You are ${age} years old`);
// document.getElementById("p3").textContent = (`Enroled: ${isStudent}`);










// // ARITHMETIC OPERATORS
//  let students = 30;
// //  students = students + 1;
// //  students = students - 1;
// //  students = students * 1;
// //  students = students / 1;
// parents = students + 10;
// // to increase an operator by only one you can use ++. eg, students++ To decrease --
// // when you see % it finds the remender of the solution
// //when you see ** it is refers to the power of e.g 4**2= 16 (4*4) e.g 2**7 (2*2*2*2*2*2*2)
//  console.log(`we are ${parents} in class`);




//     // ACCEPTING INPUT IN JS

//     // method 1
// // let userName = window.prompt("whats your userName")
// // console.log(userName);

// // method 2
// let username;

// document.getElementById("mySubmit").onclick = function(){
//       username = document.getElementById("myText").value;
//       console.log(username);
// }

// // TYPE CONVERSION IS THE ACT OF CHANGING THE DATA TYPE OF A VALUE TO ANOTHER

// // let year = window.prompt("How old are you?");
// // year = Number(year);
// year-=1; //(this means the year plus 1. It is a better way off writting year = year + 1;)

// console.log(year, typeof year);

// // const are variables that cant be changed while you assign them

// // JAVA SCRIPT COUNTER PROGRAM

const decreaseBtn = document.getElementById("decreaseBtn");
const resetBtn = document.getElementById("resetBtn");
const increaseBtn = document.getElementById("increaseBtn");
const countLabel = document.getElementById("countLabel");
let count = 0;

increaseBtn.onclick = function(){
      count++;
      countLabel.textContent = count;
}
decreaseBtn.onclick = function(){
      count--;
      countLabel.textContent = count;
}
resetBtn.onclick = function(){
      count = 0;
      countLabel.textContent = count;
}


// Random number generator

const myButton = document.getElementById("myButton");
const label1 = document.getElementById("label1");
const label2 = document.getElementById("label2");
const label3 = document.getElementById("label3");
const min = 1;
const max = 6;
let randomNum1;
let randomNum2;
let randomNum3;

myButton.onclick = function(){
     
      randomNum1 = Math.floor(Math.random() * max) + min;
      randomNum2 = Math.floor(Math.random() * max) + min;
      randomNum3 = Math.floor(Math.random() * max) + min;
      label1.textContent = randomNum1;
      label2.textContent = randomNum2;
      label3.textContent = randomNum3;
}

// IF STATEMENTS

let time = 10;
if(time < 12){
      console.log("Good morning")
}
else{
      console.log("Good afternoon")
}


let isStudent = true;

if(isStudent){                //when u checking a bolean varable it evaluates its self to be true or false. 
      console.log("Welcome students.")
}
else{
      console.log("You need to register to be a student.")
}
let age;
let license = true;
const myText = document.getElementById("myText");
const sButton = document.getElementById("sButton");
const results = document.getElementById("results");
const results2 = document.getElementById("results2");

sButton.onclick = function(){
      age = myText.value;
      age = Number(age);
if(age >= 18){
            results.textContent = 'You are eligeable to drive'  ;                           
      }                                                                          
 else if(age <= 0){                                           //else if are used to add a clause before you reach the else statement
                   results.textContent = 'Your age cant be zero';             // you can add as many else if statements as you like
            }
 else{
             results.textContent = 'You are still too young to drive';
      }
 if(age >= 18){
            results2.textContent = 'You have your license'  ;                           
      }                                                                          
 else{
             results2.textContent = 'You do not yet have your license';
      }

}

// NB: else if statemnets are used to add specific instructions to specific functions in java script

// The Analogy
// Imagine ordering food at a restaurant using a logical flow:
// if (If the user asks for pizza): Take them to the pizza menu.
// else if (If the user asks for pasta): Take them to the pasta menu instead.
// else if (If the user asks for a salad): Take them to the salad menu instead.
// else (Otherwise): If they asked for anything else (soup, a sandwich, something not on the menu), default to the main menu.


// assignment to complete the if statements for license

// creating checkbox elements with javascript

 const myCheckBox = document.getElementById("myCheckBox")
 const visaBtn = document.getElementById("visaBtn")
 const masterCardBtn = document.getElementById("masterCardBtn")
 const payPalBtn = document.getElementById("payPalBtn")
 const mySubmit = document.getElementById("mySubmit")
 const subResult = document.getElementById("subResult")
 const paymentResult = document.getElementById("paymentResult")

 mySubmit.onclick = function(){

      if(myCheckBox.checked){
        subResult.textContent = 'You are subscribed'  ;                           
      }
      else{
            subResult.textContent ='You are not subscribed'
      }

      if(visaBtn.checked){
            paymentResult.textContent = 'You are paying with Visa'
      }
      else if(masterCardBtn.checked){
            paymentResult.textContent ='You are paying with MasterCard'
      }
      else if(payPalBtn.checked){
            paymentResult.textContent ='You are paying with PayPal'
      }
      else{
            paymentResult.textContent = 'You have not selected any payment mrthod'
      }


 }
