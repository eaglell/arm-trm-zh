##### ​C6.2.169 GCSSTR

##### C6.2.169 GCSSTR

Guarded Control Stack store register

This instruction stores a doubleword from a register to memory. The address that is used for the store is calculated from a base register.

###### Integer

###### (FEAT_GCS)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a173?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a173" />

</div>

###### Encoding

<div>

    GCSSTR  <Xt>, [<Xn|SP>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_GCS) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);

</div>

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_gcsstr_xtorxzr__11">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_gcsstr_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    let effective_el : bits(2) = PSTATE.EL;
    if effective_el == PSTATE.EL then
        CheckGCSSTREnabled();
    end;
    let privileged : boolean = effective_el != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_STORE, privileged);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    Mem{64}(address, accdesc) = X{64}(t);

</div>
