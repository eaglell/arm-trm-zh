##### ​C6.2.13 ADRP

##### C6.2.13 ADRP

Form PC-relative address to 4KB page

This instruction adds an immediate value that is shifted left by 12 bits, to the PC value to form a PC-relative address, with the bottom 12 bits masked out, and writes the result to the destination register.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3ec?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3ec" />

</div>

###### Encoding

<div>

    ADRP  <Xd>, <label>

</div>

###### Decode for this encoding

<div>

    let d : integer{} = UInt(Rd);
    let imm : bits(64) = SignExtend{64}(immhi::immlo::Zeros{12});

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_adrp_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<label\>  
<a href="" id="isa_adrp_immhiimmlo_offset__2">​</a>

Is the program label whose 4KB page address is to be calculated. Its offset from the page address of this instruction, in the range +/-4GB, is encoded as “immhi:immlo” times 4096.

###### Operation

<div>

    let base : bits(64) = PC64()[63:12]::Zeros{12};
    X{64}(d) = base + imm;

</div>
