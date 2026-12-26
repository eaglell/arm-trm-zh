##### ​C6.2.360 SETF8, SETF16

##### C6.2.360 SETF8, SETF16

Evaluation of 8-bit or 16-bit flag values

This instruction sets the PSTATE.NZV flags based on the value in the specified general-purpose register. `SETF8` treats the value as an 8-bit value. `SETF16` treats the value as a 16-bit value.

The PSTATE.C flag is not affected by these instructions.

###### Integer

###### (FEAT_FlagM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a496?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a496" />

</div>

###### Encoding for the SETF8 variant

Applies when `(sz == '0')`

<div>

    SETF8  <Wn>

</div>

###### Encoding for the SETF16 variant

Applies when `(sz == '1')`

<div>

    SETF16  <Wn>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FlagM) then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = 8 << UInt(sz);
    let n : integer = UInt(Rn);

</div>

###### Assembler Symbols

\<Wn\>  
<a href="" id="isa_setf_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    let reg : bits(32) = X{32}(n);
    PSTATE.N = reg[size-1];
    PSTATE.Z = if reg[size-1:0] == Zeros{size} then ‘1’ else ‘0’;
    PSTATE.V = reg[size] XOR reg[size-1];
    //PSTATE.C unchanged;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
