##### ​J1.2.615 EffectiveBADDR

##### J1.2.615 EffectiveBADDR

<div>

    // EffectiveBADDR()
    // ================
    // Check if the given VA, held in a register BADDR field, is RESS and apply
    // CONSTRAINED UNPREDICTABLE behavior if it is not.
    func EffectiveBADDR(baddr_in : bits(64), directread : boolean) => bits(64)
    begin
        var baddr : bits(64) = baddr_in;
        // Determine top bit position based on feature support.
        let n : integer{} = (if IsFeatureImplemented(FEAT_LVA3) then 57
                             else (if IsFeatureImplemented(FEAT_LVA) then 53
                             else 49));
        // Check if the upper bits of the base address form a valid sign extension.
        if baddr[63:n] != Replicate{64-n}(baddr[n-1]) then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_BADDR_RESS);
            assert c IN {Constraint_RESS, Constraint_ALLRESS, Constraint_FAULT};
            if c == Constraint_ALLRESS || (!directread && c == Constraint_RESS) then
                baddr[63:n] = Replicate{64-n}(baddr[n-1]);
            end;
            // If c == Constraint_FAULT, baddr will cause an Address Size fault when used.
        end;
        return baddr;
    end;

</div>
