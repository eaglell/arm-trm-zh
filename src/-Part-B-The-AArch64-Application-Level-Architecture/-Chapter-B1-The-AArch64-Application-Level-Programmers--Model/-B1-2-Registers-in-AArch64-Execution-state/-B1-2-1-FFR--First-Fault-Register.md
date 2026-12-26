##### ​B1.2.1 FFR, First Fault Register

##### B1.2.1 FFR, First Fault Register

<div class="documents-inline-definition-list">

R <sub>TRLWH</sub>  
<div id="trlwh">

SVE has a dedicated First Fault Register named FFR.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPLQW</sub>  
<div id="xplqw">

The FFR captures the cumulative fault status of a sequence of SVE First-fault and Non-fault vector load instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CPQQN</sub>  
<div id="cpqqn">

The FFR and the predicate registers have the same size and format.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PBWPM</sub>  
<div id="pbwpm">

The FFR is a Special-purpose register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CGHCK</sub>  
<div id="cghck">

All bits in the FFR that are accessible at the current Exception level are initialized to 1 by using the `SETFFR` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZJVT</sub>  
<div id="wzjvt">

Bits in the FFR are indirectly set to 0 as a result of a suppressed access or suppressed fault corresponding to an *Active element* of an SVE First-fault or Non-fault vector load.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BZLJG</sub>  
<div id="bzljg">

Bits in the FFR are never set to 1 as a result of a vector load instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLZQY</sub>  
<div id="xlzqy">

After a sequence of one or more SVE First-fault or Non-fault loads that follow a `SETFFR` instruction, without any intervening `WRFFR` instruction, the FFR contains a monotonic predicate value.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>SRDGX</sub>  
<div id="srdgx">

A monotonic predicate value is one that consists of, starting from predicate element 0, a sequence of zero or more TRUE elements, followed only by zero or more FALSE elements.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQMTV</sub>  
<div id="tqmtv">

The TRUE elements in the FFR indicate the shortest sequence of consecutive elements that could contain valid data loaded from memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GHFRQ</sub>  
<div id="ghfrq">

The only instructions that directly read the FFR are:

- `RDFFR`.

- `RDFFRS`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHBRN</sub>  
<div id="lhbrn">

The only instructions that directly write the FFR are:

- `WRFFR`.

- `SETFFR`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DTHXN</sub>  
<div id="dthxn">

The `WRFFR` instruction requires that its source predicate contains a monotonic predicate value. If the source is not a monotonic predicate value, then the resulting value in the FFR is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXMMP</sub>  
<div id="xxmmp">

All direct and indirect reads and writes to the FFR occur in program order relative to other instructions, without explicit synchronization.

</div>

</div>
