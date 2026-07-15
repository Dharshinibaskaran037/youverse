// =========================
// Profile Image Upload
// =========================

const upload = document.getElementById("upload");
const profilePic = document.getElementById("profilePic");

if(upload){

upload.addEventListener("change",function(e){

const file=e.target.files[0];

if(!file) return;

const reader=new FileReader();

reader.onload=function(event){

profilePic.src=event.target.result;

}

reader.readAsDataURL(file);

});

}

// =========================
// Floating Animation
// =========================

const cards=document.querySelectorAll(".menu-card");

cards.forEach(card=>{

card.addEventListener("mouseenter",()=>{

card.style.transform="translateY(-6px) scale(1.02)";

});

card.addEventListener("mouseleave",()=>{

card.style.transform="translateY(0px) scale(1)";

});

});

// =========================
// Button Click Animation
// =========================

document.querySelectorAll(".menu-card").forEach(card=>{

card.addEventListener("click",()=>{

card.animate(

[
{transform:"scale(1)"},
{transform:"scale(.97)"},
{transform:"scale(1)"}
],

{
duration:250
}

);

});

});

// =========================
// Stars Animation
// =========================

const stars=document.querySelectorAll(".star");

stars.forEach((star,index)=>{

setInterval(()=>{

star.animate(

[
{
opacity:.4,
transform:"scale(.8)"
},

{
opacity:1,
transform:"scale(1.6)"
},

{
opacity:.4,
transform:"scale(.8)"
}

],

{
duration:2000+(index*300)
}

);

},2000);

});

// =========================
// Navbar Active
// =========================

const navs=document.querySelectorAll(".nav");

navs.forEach(nav=>{

nav.addEventListener("click",()=>{

navs.forEach(n=>n.classList.remove("active-profile"));

nav.classList.add("active-profile");

});

});