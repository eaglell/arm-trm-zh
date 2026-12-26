##### ​J1.2.543 MemNF

##### J1.2.543 MemNF

<div>

    // MemNF
    // =====
    func MemNF{size : integer{8, 16, 32, 64, 128}}(address : bits(64),
                                                   accdesc : AccessDescriptor
                                                  ) => (bits(size), boolean)
    begin
        let bytes : integer{} = size DIV 8;
        var value : bits(size);
        var bad : boolean;
        var aligned : boolean = IsAlignedSize{64}(address, bytes);
        if AArch64_CheckAlignmentFault(address, accdesc, aligned, bytes) then
            return (ARBITRARY : bits(size), TRUE);
        end;
        let atomic : boolean = (aligned ||
                                (IsFeatureImplemented(FEAT_LSE2) && AllInSCAGranule(address, bytes)));
        if !atomic then
            (value[7:0], bad) = MemSingleNF{8}(address, accdesc, aligned);
            if bad then
                return (ARBITRARY : bits(size), TRUE);
            end;
            // For subsequent bytes, if they cross to a new translation page which assigns
            // Device memory type, it is CONSTRAINED UNPREDICTABLE whether an unaligned access
            // will generate an Alignment Fault.
            if !aligned then
                let c : Constraint = ConstrainUnpredictable(Unpredictable_DEVPAGE2);
                assert c IN {Constraint_FAULT, Constraint_NONE};
                if c == Constraint_NONE then aligned = TRUE; end;
            end;
            for i = 1 to bytes-1 do
                (value[(i * 8) +: 8], bad) = MemSingleNF{8}(address+i, accdesc, aligned);
                if bad then
                    return (ARBITRARY : bits(size), TRUE);
                end;
            end;
        else
            (value, bad) = MemSingleNF{size}(address, accdesc, aligned);
            if bad then
                return (ARBITRARY : bits(size), TRUE);
            end;
        end;
        if BigEndian(accdesc.acctype) then
            value = BigEndianReverse{size}(value);
        end;
        return (value, FALSE);
    end;

</div>
