<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-cold-email-deliverability-copy.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-cold-email-deliverability-copy'
)

$ErrorActionPreference = 'Stop'
$SkillId = '352'
$SkillSlug = 'sal-cold-email-deliverability-copy'
$RepoUrl = 'https://github.com/vbc-official/sal-cold-email-deliverability-copy.git'

$RequiredInputs = @(
    @{ Field = 'Sending Domains & Mailboxes'; Detail = 'List of secondary domains, DNS access, and mailbox count planned for outbound.' },
    @{ Field = 'Target Persona & Trigger Data'; Detail = 'Buyer title, key KPIs, and verified account triggers (hiring, tech change, news).' },
    @{ Field = 'Value Proposition & Proof Points'; Detail = 'Quantified customer outcomes relevant to the persona''s specific bottleneck.' },
    @{ Field = 'Compliance & Opt-Out Rules'; Detail = 'Applicable regulations (CAN-SPAM, GDPR) and plain-text unsubscribe handling.' }
)
$Checklist = @(
    'Verified DNS checklist (SPF, DKIM, DMARC, custom tracking) for every sending domain.',
    '14-21 day warm-up and daily per-mailbox volume cap schedule.',
    '3-step plain-text email sequence templates mapped to persona triggers.',
    'Weekly deliverability & positive reply rate monitoring dashboard.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy'
            Category = 'Sales, CRM & Customer Success'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
