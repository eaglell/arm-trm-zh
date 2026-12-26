##### ​D11.1.2
Call stack recording

##### D11.1.2 Call stack recording

<div class="documents-inline-definition-list">

I <sub>ZHHFX</sub>  
<div id="zhhfx">

A history of the call stack provides useful information when debugging or optimizing a program. Typically, the call stack is collected at important points by unwinding the stack to collect the return address stored in each frame. This unwinding procedure can be intrusive or impractical, due to the need to analyze large amounts of memory and because the stack frames are variable in size, although some of this is mitigated by the use of frame pointers. Providing the call stack in a format which is simpler to extract at run time can substantially reduce the cost of collecting the call stack, and make new usage models possible.

</div>

</div>

<div class="documents-inline-definition-list">

G <sub>HXYWV</sub>  
<div id="hxywv">

To reduce the costs of collecting the call stack information, the Guarded Control Stack provides means to automatically collect return addresses in easily accessible memory.

</div>

</div>
