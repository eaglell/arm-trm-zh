##### ​J1.4.836 PAWithinGPCBypassWindow

##### J1.4.836 PAWithinGPCBypassWindow

<div>

    // PAWithinGPCBypassWindow()
    // =========================
    // Check if the supplied address is within a GPC Bypass window.
    func PAWithinGPCBypassWindow(pa_in : bits(56)) => boolean
    begin
        // Only check the top 26 bits as the minimum window size is 1GB
        let pa : bits(26) = pa_in[55:30];
        let gpcbwl : integer{} = UInt(GPCBW_EL3().BWSIZE);
        let gpcbwu : integer{} = 9 + UInt(GPCBW_EL3().BWSTRIDE);
        return pa[gpcbwu:gpcbwl] == GPCBW_EL3().BWADDR[gpcbwu:gpcbwl];
    end;

</div>
