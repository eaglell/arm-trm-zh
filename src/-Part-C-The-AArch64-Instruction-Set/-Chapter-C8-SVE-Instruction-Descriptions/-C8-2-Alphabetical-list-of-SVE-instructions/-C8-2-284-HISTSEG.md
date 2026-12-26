##### ​C8.2.284
HISTSEG

##### C8.2.284 HISTSEG

Count matching elements in vector segments

This instruction compares each 8-bit byte element of the first source vector with all of the elements in the corresponding 128-bit segment of the second source vector and places the count of matching elements in the corresponding element of the destination vector. This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa2d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa2d" />

</div>

###### Encoding

<div>

    HISTSEG  <Zd>.B, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) then EndOfDecode(Decode_UNDEF); end;
    if size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8;
    let d : integer = UInt(Zd);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_histseg_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_histseg_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_histseg_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer{} = VL DIV 128;
    let eltspersegment : integer{} = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for b = 0 to segments-1 do
        for s = 0 to eltspersegment-1 do
            var count : integer = 0;
            let e : integer{} = eltspersegment * b + s;
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            for i = 0 to eltspersegment-1 do
                let e2 : integer{} = eltspersegment * b + i;
                let element2 : bits(esize) = GetElem{esize, VL}(operand2, e2);
                if element1 == element2 then
                    count = count + 1;
                end;
            end;
            result = SetElem{VL, esize}(result, e, count[esize-1:0]);
        end;
    end;
    Z{VL}(d) = result;

</div>
