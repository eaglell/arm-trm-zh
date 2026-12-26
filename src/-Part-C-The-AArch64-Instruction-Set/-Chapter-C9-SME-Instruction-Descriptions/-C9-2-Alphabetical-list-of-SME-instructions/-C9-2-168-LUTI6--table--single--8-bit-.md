##### ​C9.2.168
LUTI6 (table, single, 8-bit)

##### C9.2.168 LUTI6 (table, single, 8-bit)

Lookup table read with 6-bit indexes (single)

This instruction copies indexed 8-bit elements from ZT0 to the destination vector using packed 6-bit indexes from the bottom three quarters of the source vector. This instruction is unpredicated.

###### SME2

###### (FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899e2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899e2" />

</div>

###### Encoding

<div>

    LUTI6  <Zd>.B, ZT0, <Zn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p3) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8;
    let isize : integer{} = 6;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_luti6_z_ztz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_luti6_z_ztz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    CheckSMEZT0Enabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let indexes : bits(VL) = Z{VL}(n); // Only 3/4 used
    let table : bits(512) = ZT0{512}();
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer{} = UInt(indexes[(e * isize) +: isize]);
        let element : bits(esize) = GetElem{esize, 512}(table, index);
        result = SetElem{VL, esize}(result, e, element);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
