##### ​C6.2.136 CRC32CB, CRC32CH, CRC32CW,
CRC32CX

##### C6.2.136 CRC32CB, CRC32CH, CRC32CW, CRC32CX

CRC32C checksum

This instruction performs a cyclic redundancy check (CRC) calculation on a value held in a general-purpose register. It takes an input CRC value in the first source operand, performs a CRC on the input value in the second source operand, and returns the output CRC value. The second source operand can be 8, 16, 32, or 64 bits. To align with common usage, the bit order of the values is reversed as part of the operation, and the polynomial `0x1EDC6F41` is used for the CRC calculation.

In an Armv8.0 implementation, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.1, it is mandatory for all implementations to implement this instruction.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-85-ID-AA64ISAR0-EL1--AArch64-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_aa64isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-85-ID-AA64ISAR0-EL1--AArch64-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_aa64isar0_el1">ID_AA64ISAR0_EL1</a>.CRC32 indicates whether this instruction is supported.

###### CRC

###### (FEAT_CRC32)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a00?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a00" />

</div>

###### Encoding for the CRC32CB variant

Applies when `(sf == '0' && sz == '00')`

<div>

    CRC32CB  <Wd>, <Wn>, <Wm>

</div>

###### Encoding for the CRC32CH variant

Applies when `(sf == '0' && sz == '01')`

<div>

    CRC32CH  <Wd>, <Wn>, <Wm>

</div>

###### Encoding for the CRC32CW variant

Applies when `(sf == '0' && sz == '10')`

<div>

    CRC32CW  <Wd>, <Wn>, <Wm>

</div>

###### Encoding for the CRC32CX variant

Applies when `(sf == '1' && sz == '11')`

<div>

    CRC32CX  <Wd>, <Wn>, <Xm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CRC32) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    if sf == ‘1’ && sz != ‘11’ then EndOfDecode(Decode_UNDEF); end;
    if sf == ‘0’ && sz == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = 8 << UInt(sz);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_crc32c_wdorwzr__2">​</a>

Is the 32-bit name of the general-purpose accumulator output register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_crc32c_wnorwzr__4">​</a>

Is the 32-bit name of the general-purpose accumulator input register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_crc32c_wmorwzr__5">​</a>

Is the 32-bit name of the general-purpose data source register, encoded in the “Rm” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_crc32c_xmorxzr__8">​</a>

Is the 64-bit name of the general-purpose data source register, encoded in the “Rm” field.

###### Operation

<div>

    let acc : bits(32) = X{32}(n);       // accumulator
    let val : bits(size) = X{size}(m);   // input value
    let poly : bits(32) = 0x1EDC6F41[0+:32];
    let tempacc : bits(32+size) = BitReverse{32}(acc)::Zeros{size};
    let tempval : bits(size+32) = BitReverse{size}(val)::Zeros{32};
    // Poly32Mod2 on a bitstring does a polynomial Modulus over {0,1} operation
    X{32}(d) = BitReverse{32}(Poly32Mod2{32+size}(tempacc XOR tempval, poly));

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
