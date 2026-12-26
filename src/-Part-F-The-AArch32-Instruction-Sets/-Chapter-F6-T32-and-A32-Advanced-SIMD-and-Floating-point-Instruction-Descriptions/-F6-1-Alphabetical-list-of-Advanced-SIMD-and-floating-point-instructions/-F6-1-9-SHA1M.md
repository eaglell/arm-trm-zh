##### ​F6.1.9 SHA1M

##### F6.1.9 SHA1M

SHA1 hash update (majority).

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-9-SHA1M?lang=en#isa_sha1m_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-9-SHA1M?lang=en#isa_sha1m_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-9-SHA1M?lang=en#isa_sha1m_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-9-SHA1M?lang=en#isa_sha1m_iclass_t1">T1</a>).

###### A1

###### (FEAT_SHA1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa77?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa77" />

</div>

###### Encoding

<div>

    SHA1M.32  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SHA1) then Undefined(); end;
    if Q != ‘1’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);

</div>

###### T1

###### (FEAT_SHA1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a480?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a480" />

</div>

###### Encoding

<div>

    SHA1M.32  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_SHA1) then Undefined(); end;
    if Q != ‘1’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<Qd\>  
<a href="" id="isa_sha1m_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_sha1m_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_sha1m_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckCryptoEnabled32();
        var x : bits(128) = Q(d>>1);
        var y : bits(32) = Q(n>>1)[31:0]; // Note: 32 bits wide
        let w : bits(128) = Q(m>>1);
        for e = 0 to 3 do
            let t : bits(32) = SHAmajority{32}(x[63:32], x[95:64], x[127:96]);
            y = y + ROL(x[31:0], 5) + t + GetElem{32, 128}(w, e);
            x[63:32] = ROL(x[63:32], 30);
            let yx : bits(160) = ROL(y::x, 32);
            (y, x) = (yx[128+:32], yx[0+:128]);
        end;
        Q(d>>1) = x;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
