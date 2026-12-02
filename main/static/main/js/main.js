const menuBtn=document.getElementById('menuBtn');
const navLinks=document.getElementById('navLinks');
if(menuBtn&&navLinks){
  menuBtn.addEventListener('click',()=>navLinks.classList.toggle('open'));
  navLinks.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>navLinks.classList.remove('open')));
}
const observer=new IntersectionObserver((entries)=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target);}})},{threshold:0.12});
document.querySelectorAll('.reveal').forEach(el=>observer.observe(el));

const gaProjectForm=document.getElementById('ga-project-form');
if(gaProjectForm){
  gaProjectForm.addEventListener('submit',function(event){
    event.preventDefault();
    const data=new FormData(gaProjectForm);
    const message=['Hello Graphic Audition, I would like to discuss a project.','Name: '+data.get('name'),'Email: '+data.get('email'),'Company: '+(data.get('company')||'Not specified'),'Service: '+data.get('service'),'Budget: '+(data.get('budget')||'Not specified'),'Project details: '+data.get('details')].join('\n');
    window.location.href='https://wa.me/'+gaProjectForm.dataset.phone+'?text='+encodeURIComponent(message);
  });
}
