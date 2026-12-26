##### ​J1.3.248 AArch32_GetS2TTWParams

##### J1.3.248 AArch32_GetS2TTWParams

<div>

    // AArch32_GetS2TTWParams()
    // ========================
    // Gather walk parameters for stage 2 translation
    func AArch32_GetS2TTWParams() => S2TTWParams
    begin
        var walkparams : S2TTWParams;
        walkparams.tgx  = TGx_4KB;
        walkparams.s    = VTCR().S;
        walkparams.t0sz = VTCR().T0SZ;
        walkparams.sl0  = VTCR().SL0;
        walkparams.irgn = VTCR().IRGN0;
        walkparams.orgn = VTCR().ORGN0;
        walkparams.sh   = VTCR().SH0;
        walkparams.ee   = HSCTLR().EE;
        walkparams.ptw  = HCR().PTW;
        walkparams.vm   = HCR().VM OR HCR().DC;
        // VTCR.S must match VTCR.T0SZ[3]
        if walkparams.s != walkparams.t0sz[3] then
            (-, walkparams.t0sz) = ConstrainUnpredictableBits{4}(Unpredictable_RESVTCRS);
        end;
        return walkparams;
    end;

</div>
