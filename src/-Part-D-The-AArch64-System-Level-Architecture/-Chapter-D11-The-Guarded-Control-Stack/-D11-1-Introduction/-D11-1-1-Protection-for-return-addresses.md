##### ​D11.1.1 Protection for return
addresses

##### D11.1.1 Protection for return addresses

<div class="documents-inline-definition-list">

I <sub>NTVZJ</sub>  
<div id="ntvzj">

*Return oriented programming* (ROP) is a common method used by attackers to execute code in a way that was not intended and to bypass security defenses. ROP techniques involve changing the return address of procedure calls to cause execution to change to a different path. Since the return address of procedures is often stored on the stack, once an attacker has basic write capabilities to data memory, it has the ability to change the return addresses. Technologies such as Pointer Authentication help to significantly reduce the scope of an attack and the scenarios in which attacks are possible.

</div>

</div>

<div class="documents-inline-definition-list">

G <sub>HMVDQ</sub>  
<div id="hmvdq">

To further improve the integrity of return addresses, the Guarded Control Stack provides means to securely store return addresses such that they are immutable, and provides means to check a return address has not been compromised.

</div>

</div>
