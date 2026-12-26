##### ​J1.2.756 AArch64_SS2OutputPASpace

##### J1.2.756 AArch64_SS2OutputPASpace

<div>

    // AArch64_SS2OutputPASpace()
    // ==========================
    // Assign PA Space to output of Secure stage 2 translation
    func AArch64_SS2OutputPASpace(walkparams : S2TTWParams, ipaspace : PASpace) => PASpace
    begin
        if ipaspace == PAS_Secure then
            if walkparams.[sw, sa] == ‘00’ then
                return PAS_Secure;
            else
                return PAS_NonSecure;
            end;
        else
            if walkparams.[sw, sa, nsw, nsa] == ‘0000’ then
                return PAS_Secure;
            else
                return PAS_NonSecure;
            end;
        end;
    end;

</div>
