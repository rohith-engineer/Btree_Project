document.addEventListener("DOMContentLoaded", function(){

const table = document.getElementById("sheet");

if(!table){
console.error("Table element not found");
return;
}

for(let i=0;i<20;i++){

let tr=document.createElement("tr");

for(let j=0;j<10;j++){

let td=document.createElement("td");

let input=document.createElement("input");

input.type="text";
input.style.width="100px";
input.style.height="30px";
input.style.border="none";

td.appendChild(input);

tr.appendChild(td);

}

table.appendChild(tr);

}

window.downloadSheet=function(){

let data=[]

for(let r of table.rows){

let row=[]

for(let c of r.cells){

row.push(c.firstChild.value)

}

data.push(row)

}

fetch("/download/",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({data:data})
})

}

}); 