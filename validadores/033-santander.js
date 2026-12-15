/* Regras do validador de remessa CNAB240 — Santander (033).
 *
 * Movidas de Validador_CNAB240_Santander.html sem mudança de regra: o código abaixo é o mesmo
 * daquela página, sem a parte de tela. A tela é Validador_CNAB240.html,
 * que reconhece o banco pelo header do arquivo (posições 1-3) e chama
 * window.CNAB_REMESSA['033'].validar(linhas).
 *
 * validar(linhas) devolve { iss, fr, recs }:
 *   iss   ocorrências  { line, sev: 'ERROR'|'WARN'|'OK', seg, msg }
 *   fr    campos       { ln, seg, campo, pi, pf, esp, enc, st, det, fix }
 *   recs  estrutura    { ln, desc, ind, ok }
 */
(function () {
const BANCO='033';

/* ─── helpers ─────────────────────────────────────────────── */
function p(l,a,b){return l.substring(a-1,b);}
function isBl(s){return/^\s*$/.test(s);}
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function isNum(s){return/^\d+$/.test(s);}
function chkDt(s){
  if(!/^\d{8}$/.test(s))return{ok:false,msg:`Formato inválido (DDMMAAAA): "${s}"`};
  const d=+s.slice(0,2),m=+s.slice(2,4),y=+s.slice(4);
  const mx=[0,31,29,31,30,31,30,31,31,30,31,30,31];
  if(m<1||m>12)return{ok:false,msg:`Mês inválido: ${m}`};
  if(d<1||d>mx[m])return{ok:false,msg:`Dia ${d} inválido para mês ${m}`};
  if(y<2000||y>2099)return{ok:false,msg:`Ano ${y} fora de 2000–2099`};
  return{ok:true};
}
function chkCPF(s){const n=s.replace(/\D/g,'');if(n.length!==11||/^(\d)\1{10}$/.test(n))return false;let a=0;for(let i=0;i<9;i++)a+=+n[i]*(10-i);let r=(a*10)%11;if(r>=10)r=0;if(r!==+n[9])return false;let b=0;for(let i=0;i<10;i++)b+=+n[i]*(11-i);let s2=(b*10)%11;if(s2>=10)s2=0;return s2===+n[10];}
/* CNPJ alfanumérico (V11.7, Nota G042): 12 caracteres [0-9A-Z] + 2 dígitos
   verificadores. No cálculo do DV cada caractere vale o código ASCII − 48
   (regra da Receita Federal); para CNPJ só numérico o resultado é o mesmo. */
function chkCNPJ(s){const n=s.replace(/[^0-9A-Za-z]/g,'');if(!/^[0-9A-Z]{12}\d{2}$/.test(n)||/^(.)\1{13}$/.test(n))return false;const c=l=>{let sm=0,pp=l-7;for(let i=0;i<l;i++){sm+=(n.charCodeAt(i)-48)*pp--;if(pp<2)pp=9;}return sm%11<2?0:11-sm%11;};return c(12)===+n[12]&&c(13)===+n[13];}
/* Campo de CPF/CNPJ alinhado à direita com zeros (Nota G042): CPF só dígitos;
   CNPJ numérico ou alfanumérico. ti = tipo de inscrição ("1" CPF, "2" CNPJ).
   Devolve a mensagem de erro, ou '' se o formato está certo. */
function fmtInscr(v,ti){
  if(ti==='1')return /^\d+$/.test(v)?'':'CPF deve ter só dígitos, com zeros à esquerda';
  const cnpj=new RegExp(`^0{${v.length-14}}[0-9A-Z]{12}\\d{2}$`);
  if(ti==='2')return cnpj.test(v)?'':'CNPJ deve ter 12 caracteres (A–Z maiúsculas ou 0–9) + 2 dígitos verificadores, com zeros à esquerda';
  return /^\d+$/.test(v)||cnpj.test(v)?'':'Deve conter CPF (só dígitos) ou CNPJ (numérico ou alfanumérico), com zeros à esquerda';
}
/* DV do CPF/CNPJ de um campo já no formato certo; '' se ok ou não aplicável. */
function dvInscr(v,ti){
  if(ti==='1'&&/^\d+$/.test(v))return chkCPF(v.slice(-11))?'':`CPF "${v.slice(-11)}" com DV inválido`;
  if(ti==='2'&&!fmtInscr(v,'2'))return chkCNPJ(v.slice(-14))?'':`CNPJ "${v.slice(-14)}" com DV inválido`;
  return '';
}

/* Código do Convênio (33–52), Nota G009: BBBBAAAACCCCCCCCCCCC =
   banco "0033" (4) + agência sem DV (4) + convênio com zeros à esquerda (12).
   A G009 escreve o banco como "033" num campo de 4; a leitura "0033" é a
   coerente com o resto do layout, mas o manual não soletra — por isso só WARN.
   A agência embutida é comparada com os 4 últimos dígitos da 53–57. */
function chkConv(ln){
  const cv=p(ln,33,52),ag=p(ln,53,57),ok=/^\d{20}$/.test(cv);
  return [
    {test:ok,sev:'ERROR',msg:`Deve ter 20 dígitos no formato BBBBAAAACCCCCCCCCCCC (0033 + agência 4 díg. + convênio 12 díg.), encontrado "${cv}"`},
    {test:!ok||cv.slice(0,4)==='0033',sev:'WARN',msg:`Posições 33–36 deveriam ser o banco "0033", encontrado "${cv.slice(0,4)}"`},
    {test:!ok||!/^\d{5}$/.test(ag)||cv.slice(4,8)===ag.slice(1),sev:'WARN',msg:`Agência embutida no convênio (37–40) "${cv.slice(4,8)}" não confere com a agência do campo 53–57 ("${ag}")`}
  ];
}

/* CF = checkField */
function CF(ctx,campo,ini,fim,ln,checks,esp,fix=null){
  const val=p(ln,ini,fim);let st='OK',det='',af=fix;
  for(const c of checks){
    if(!c.test){
      st=c.sev==='ERROR'?'ERROR':(st!=='ERROR'?'WARN':'ERROR');
      det=c.msg;if(c.fix!==undefined)af=c.fix;
      ctx.iss.push({line:ctx.ln,sev:c.sev,seg:ctx.seg,msg:`[${campo}] ${c.msg}`});
    }
  }
  ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo,pi:ini,pf:fim,esp,enc:val,st,det,fix:af});
}

/* ═══════════════════════════════════════════════════════════
   VALIDATORS — SANTANDER CNAB240 YLEC_2403 V.11.7
   ═══════════════════════════════════════════════════════════ */

/* ── Header de Arquivo (Tipo 0) ────────────────────────────── */
function vHA(ctx,ln){
  CF(ctx,'01.0 Código do Banco (1–3)',1,3,ln,[{test:p(ln,1,3)===BANCO,sev:'ERROR',msg:`Deve ser "${BANCO}", encontrado "${p(ln,1,3)}"`}],'"033"',BANCO);
  CF(ctx,'02.0 Lote de Serviço (4–7)',4,7,ln,[{test:p(ln,4,7)==='0000',sev:'ERROR',msg:`Deve ser "0000", encontrado "${p(ln,4,7)}"`}],'"0000"','0000');
  CF(ctx,'03.0 Tipo de Registro (8)',8,8,ln,[{test:p(ln,8,8)==='0',sev:'ERROR',msg:`Deve ser "0", encontrado "${p(ln,8,8)}"`}],'"0"','0');
  CF(ctx,'04.0 Filler FEBRABAN (9–17)',9,17,ln,[{test:isBl(p(ln,9,17)),sev:'WARN',msg:`Deve ser 9 brancos, encontrado: "${p(ln,9,17).trim()}"`}],'9 brancos','         ');
  const ti=p(ln,18,18);
  CF(ctx,'05.0 Tipo de Inscrição da Empresa (18)',18,18,ln,[{test:['1','2'].includes(ti),sev:'ERROR',msg:`Deve ser "1"(CPF) ou "2"(CNPJ), encontrado "${ti}"`}],'"1"=CPF / "2"=CNPJ');
  const ni=p(ln,19,32);
  CF(ctx,'06.0 Número de Inscrição da Empresa (19–32)',19,32,ln,[
    {test:!fmtInscr(ni,ti),sev:'ERROR',msg:`${fmtInscr(ni,ti)}. Encontrado "${ni}"`},
    {test:!dvInscr(ni,ti),sev:'WARN',msg:dvInscr(ni,ti)}
  ],'14 posições: CPF (dígitos) ou CNPJ numérico/alfanumérico, zeros à esquerda (G042)');
  CF(ctx,'07.0 Código do Convênio no Banco (33–52)',33,52,ln,chkConv(ln),'0033 + Agência (4, sem DV) + Convênio (12, zeros à esquerda) = 20 dígitos (G009). Ex: 00330001000000001234');
  CF(ctx,'08.0 Agência Mantenedora da Conta (53–57)',53,57,ln,[{test:/^\d{5}$/.test(p(ln,53,57)),sev:'ERROR',msg:`Deve ser 5 dígitos, encontrado "${p(ln,53,57)}"`}],'5 dígitos numéricos');
  CF(ctx,'09.0 DV da Agência (58)',58,58,ln,[{test:p(ln,58,58).trim().length<=1,sev:'WARN',msg:'DV da agência: 1 char ou branco (opcional)'}],'1 char ou branco (opcional)');
  CF(ctx,'10.0 Conta Corrente (59–70)',59,70,ln,[{test:/^\d{12}$/.test(p(ln,59,70)),sev:'ERROR',msg:`Deve ter 12 dígitos, encontrado "${p(ln,59,70)}"`}],'12 dígitos numéricos (zeros à esquerda)');
  CF(ctx,'11.0 DV da Conta (71)',71,71,ln,[{test:p(ln,71,71).trim().length>0,sev:'WARN',msg:'DV da conta deve ser informado'}],'1 caractere (dígito verificador)');
  CF(ctx,'12.0 DV Agência/Conta (72)',72,72,ln,[{test:p(ln,72,72)===' ',sev:'WARN',msg:`Deve ser branco (Santander), encontrado "${p(ln,72,72)}"`}],'Branco (Santander)',' ');
  CF(ctx,'13.0 Nome da Empresa (73–102)',73,102,ln,[{test:p(ln,73,102).trim().length>0,sev:'ERROR',msg:'Nome da empresa não pode ser vazio'}],'Alfanumérico, obrigatório, alinhado à esquerda');
  CF(ctx,'14.0 Nome do Banco (103–132)',103,132,ln,[{test:p(ln,103,132).toUpperCase().includes('SANTANDER'),sev:'WARN',msg:`Deve conter "SANTANDER", encontrado "${p(ln,103,132).trim()}"`}],'"BANCO SANTANDER" (30 posições)','BANCO SANTANDER               ');
  CF(ctx,'15.0 Filler (133–142)',133,142,ln,[{test:isBl(p(ln,133,142)),sev:'WARN',msg:'Deve ser branco (10 brancos)'}],'10 brancos','          ');
  const rr=p(ln,143,143);
  CF(ctx,'16.0 Código Remessa/Retorno (143)',143,143,ln,[{test:['1','2'].includes(rr),sev:'ERROR',msg:`Deve ser "1"(Remessa) ou "2"(Retorno), encontrado "${rr}"`}],'"1"=Remessa / "2"=Retorno','1');
  const dg=p(ln,144,151);
  CF(ctx,'17.0 Data de Geração (144–151)',144,151,ln,[
    {test:/^\d{8}$/.test(dg),sev:'ERROR',msg:`Deve ser DDMMAAAA, encontrado "${dg}"`},
    {test:dg==='00000000'||!(/^\d{8}$/.test(dg))||chkDt(dg).ok,sev:'ERROR',msg:/^\d{8}$/.test(dg)&&dg!=='00000000'?chkDt(dg).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA (ex: 15032025)');
  CF(ctx,'18.0 Hora de Geração (152–157)',152,157,ln,[{test:/^\d{6}$/.test(p(ln,152,157))||isBl(p(ln,152,157)),sev:'WARN',msg:`Deve ser HHMMSS, encontrado "${p(ln,152,157)}"`}],'HHMMSS (ex: 143022)');
  CF(ctx,'19.0 NSA — Número Sequencial do Arquivo (158–163)',158,163,ln,[{test:/^\d{6}$/.test(p(ln,158,163)),sev:'WARN',msg:`Deve ser 6 dígitos, encontrado "${p(ln,158,163)}"`}],'6 dígitos, incremental. ATENÇÃO: 1-10 = modo teste se contratado!');
  CF(ctx,'20.0 Versão do Layout (164–166)',164,166,ln,[{test:p(ln,164,166)==='060',sev:'WARN',msg:`Santander usa versão "060", encontrado "${p(ln,164,166)}"`}],'"060" (Santander V.11.7)','060');
  CF(ctx,'21.0 Densidade de Gravação (167–171)',167,171,ln,[{test:/^\d{5}$/.test(p(ln,167,171))||isBl(p(ln,167,171)),sev:'WARN',msg:`Deve ser 5 dígitos ou brancos, encontrado "${p(ln,167,171)}"`}],'5 dígitos ou brancos (opcional)');
  CF(ctx,'22.0 Uso Reservado Banco (172–191)',172,191,ln,[{test:isBl(p(ln,172,191)),sev:'WARN',msg:'Deve ser brancos'}],'20 brancos','                    ');
  CF(ctx,'23.0 Uso Reservado Empresa (192–211)',192,211,ln,[],'Opcional, de uso livre da empresa (20 posições)');
  CF(ctx,'24.0 Filler (212–230)',212,230,ln,[{test:isBl(p(ln,212,230)),sev:'WARN',msg:'Deve ser brancos'}],'19 brancos');
  CF(ctx,'25.0 Ocorrências p/ Retorno (231–240)',231,240,ln,[{test:isBl(p(ln,231,240))||/^0+$/.test(p(ln,231,240)),sev:'WARN',msg:'Deve ser brancos na remessa'}],'10 brancos na remessa','          ');
}

/* ── Header de Lote (Tipo 1) ───────────────────────────────── */
function vHL(ctx,ln){
  CF(ctx,'01.1 Código do Banco (1–3)',1,3,ln,[{test:p(ln,1,3)===BANCO,sev:'ERROR',msg:`Deve ser "${BANCO}", encontrado "${p(ln,1,3)}"`}],'"033"',BANCO);
  CF(ctx,'03.1 Tipo de Registro (8)',8,8,ln,[{test:p(ln,8,8)==='1',sev:'ERROR',msg:`Deve ser "1", encontrado "${p(ln,8,8)}"`}],'"1"','1');
  CF(ctx,'04.1 Tipo da Operação (9)',9,9,ln,[{test:p(ln,9,9)==='C'||p(ln,9,9)==='I',sev:'ERROR',msg:`Deve ser "C"(Crédito) ou "I"(Informações DDA), encontrado "${p(ln,9,9)}"`}],'"C"=Crédito / "I"=Informações DDA','C');
  const ts=p(ln,10,11);
  const tsValidos=['03','10','14','20','22','23','29','50','60','70','75','80','90','98'];
  CF(ctx,'05.1 Tipo de Serviço (10–11)',10,11,ln,[{test:tsValidos.includes(ts),sev:'WARN',msg:`Tipo "${ts}" incomum. Válidos: 03=Boleto/PIX QR · 20=Fornecedor · 22=Tributos · 23=Interoperabilidade · 98=Diversos`}],'03=Boleto/PIX QR · 20=Fornecedor · 22=Tributos · 23=Interoperab. · 98=Diversos');
  const fo=p(ln,12,13);
  const foValidos=['01','03','05','10','11','16','17','20','25','26','27','30','31','35','45','47'];
  const foExcluidas={'22':'GARE-SP ICMS','23':'GARE-SP DR','24':'GARE-SP ITCMD'}; // serviço excluído na V11.7
  CF(ctx,'06.1 Forma de Lançamento (12–13)',12,13,ln,[
    {test:!foExcluidas[fo],sev:'ERROR',msg:`Forma "${fo}" (${foExcluidas[fo]}) foi excluída na V11.7: o Santander não aceita mais pagamento de GARE-SP`},
    {test:!!foExcluidas[fo]||foValidos.includes(fo),sev:'WARN',msg:`Forma "${fo}" desconhecida. Santander: 01=CC 03=TED 05=Poupança 10=OP 11=TribCB 16=DARF 17=GPS 20=Caixa 25=IPVA 26=Licenc. 27=DPVAT 30=BoletoSantander 31=OutrosBancos 35=OCT 45=PIX 47=PIX_QR`}
  ],'01=CC · 03=TED · 05=Poupança · 10=OP · 11=TribCB · 30/31=Boleto · 35=OCT · 45=PIX · 47=PIX_QR');
  const ve=p(ln,14,16);
  // Versão do lote: Seg A = 031, DDA = 020, demais = 030
  const veEsp=ts==='03'&&p(ln,9,9)==='I'?'020':fo==='45'||fo==='47'||fo==='01'||fo==='03'||fo==='05'?'031':'030';
  CF(ctx,'07.1 Versão do Lote (14–16)',14,16,ln,[
    {test:/^\d{3}$/.test(ve),sev:'WARN',msg:`Deve ser 3 dígitos, encontrado "${ve}"`},
    {test:ve===veEsp||['030','031'].includes(ve),sev:'WARN',msg:`Santander: Seg A/PIX = 031, demais = 030, DDA = 020. Esperado "${veEsp}", encontrado "${ve}"`}
  ].filter(c=>c.msg!==''),'031=Seg.A/PIX · 030=Demais Segs · 020=DDA',veEsp);
  CF(ctx,'08.1 Filler (17)',17,17,ln,[{test:p(ln,17,17)===' '||p(ln,17,17)==='0',sev:'WARN',msg:`Deve ser branco, encontrado "${p(ln,17,17)}"`}],'1 branco',' ');
  CF(ctx,'09.1 Tipo de Inscrição da Empresa (18)',18,18,ln,[{test:['1','2'].includes(p(ln,18,18)),sev:'WARN',msg:`Deve ser "1"(CPF) ou "2"(CNPJ), encontrado "${p(ln,18,18)}"`}],'"1"=CPF / "2"=CNPJ');
  const tiE=p(ln,18,18),niE=p(ln,19,32);
  CF(ctx,'10.1 Número de Inscrição da Empresa (19–32)',19,32,ln,[
    {test:!fmtInscr(niE,tiE),sev:'ERROR',msg:`${fmtInscr(niE,tiE)}. Encontrado "${niE}"`},
    {test:!dvInscr(niE,tiE),sev:'WARN',msg:dvInscr(niE,tiE)}
  ],'14 posições: CPF (dígitos) ou CNPJ numérico/alfanumérico, zeros à esquerda (G042)');
  CF(ctx,'11.1 Código do Convênio (33–52)',33,52,ln,chkConv(ln),'0033 + Agência (4, sem DV) + Convênio (12, zeros à esquerda) = 20 dígitos (G009)');
  CF(ctx,'12.1 Agência Mantenedora (53–57)',53,57,ln,[{test:/^\d{5}$/.test(p(ln,53,57)),sev:'ERROR',msg:`Deve ser 5 dígitos, encontrado "${p(ln,53,57)}"`}],'5 dígitos numéricos');
  CF(ctx,'13.1 Conta Corrente (59–70)',59,70,ln,[{test:/^\d{12}$/.test(p(ln,59,70)),sev:'ERROR',msg:`Deve ter 12 dígitos, encontrado "${p(ln,59,70)}"`}],'12 dígitos numéricos');
  CF(ctx,'14.1 Nome da Empresa (73–102)',73,102,ln,[{test:p(ln,73,102).trim().length>0,sev:'ERROR',msg:'Nome da empresa obrigatório'}],'Alfanumérico, obrigatório');
  CF(ctx,'15.1 DV Agência/Conta (72)',72,72,ln,[{test:isBl(p(ln,72,72))||p(ln,72,72)==='0',sev:'WARN',msg:`Deve ser branco (Santander), encontrado "${p(ln,72,72)}"`}],'Branco');
  CF(ctx,'25.1 Ocorrências p/ Retorno (231–240)',231,240,ln,[{test:isBl(p(ln,231,240))||/^0+$/.test(p(ln,231,240)),sev:'WARN',msg:'Deve ser brancos na remessa'}],'10 brancos na remessa','          ');
  // Validações cruzadas de forma/serviço Santander
  if(fo==='47'&&!['03','20','98'].includes(ts))ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] PIX QR (Forma 47) usualmente em Tipo Serviço 03 (Boleto/PIX QR). Encontrado: "${ts}".`});
  if(fo==='35'&&ts!=='20')ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] OCT (Forma 35) é esperado no Tipo Serviço 20 (Fornecedor). Encontrado: "${ts}".`});
  if(fo==='45'&&ts==='22')ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] PIX Transferência (Forma 45) não é usual com Tipo 22 (Tributos).`});
  if(fo==='23'&&ts!=='23')ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] Interoperabilidade (Forma 23) deve usar Tipo Serviço 23. Encontrado: "${ts}".`});
  return{ts,fo};
}

/* ── Segmento A ─────────────────────────────────────────────── */
function vSA(ctx,ln,fo){
  CF(ctx,'01.3A Código do Banco (1–3)',1,3,ln,[{test:p(ln,1,3)===BANCO,sev:'ERROR',msg:`Deve ser "${BANCO}", encontrado "${p(ln,1,3)}"`}],'"033"',BANCO);
  CF(ctx,'05.3A Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='A',sev:'ERROR',msg:`Deve ser "A", encontrado "${p(ln,14,14)}"`}],'"A"','A');
  const tm=p(ln,15,15);
  CF(ctx,'06.3A Tipo de Movimento (15)',15,15,ln,[{test:['0','3','5','8','9'].includes(tm),sev:'ERROR',msg:`Deve ser 0=Inclusão 3=Estorno 5=Alteração 8=Compror 9=Exclusão. Encontrado "${tm}"`}],'"0"=Inclusão / "5"=Alteração / "9"=Exclusão','0');
  const ci=p(ln,16,17);
  CF(ctx,'07.3A Código de Instrução (16–17)',16,17,ln,[{test:['00','09','10','11','14','33'].includes(ci),sev:'WARN',msg:`Código instrução "${ci}" incomum. 00=LiberIncl 09=BlqPendAut 10=LibToBloq 11=BloqToLib 14=Autorização 33=Estorno`}],'00=Liberado · 09=Bloq.Pendente · 14=Autorização','00');
  const cm=p(ln,18,20);
  CF(ctx,'08.3A Código Câmara de Compensação (18–20)',18,20,ln,[{test:['000','009','018','810','888'].includes(cm),sev:'WARN',msg:`Câmara "${cm}" incomum. 000=CC/OP 009=PIX 018=TED CIP 810=TED STR 888=TED sem código BACEN`}],'000=CC/OP · 009=PIX · 018=TED CIP · 810=TED STR · 888=TED ISPB');
  if(fo==='03'&&!['018','810','888'].includes(cm))ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] TED (Forma 03) usa Câmara 018 ou 810. Encontrado: "${cm}"`});
  if(fo==='45'&&cm!=='009')ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] PIX (Forma 45) usa Câmara 009. Encontrado: "${cm}"`});
  if((fo==='01'||fo==='10'||fo==='20')&&cm!=='000')ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[Santander] CC/OP/Caixa (Forma ${fo}) usa Câmara 000. Encontrado: "${cm}"`});
  CF(ctx,'09.3A Banco Favorecido (21–23)',21,23,ln,[{test:/^\d{3}$/.test(p(ln,21,23)),sev:'ERROR',msg:`Deve ter 3 dígitos, encontrado "${p(ln,21,23)}"`}],'3 dígitos (código BACEN)');
  CF(ctx,'10.3A Agência Favorecido (24–28)',24,28,ln,[{test:/^\d{5}$/.test(p(ln,24,28))||p(ln,24,28)==='00000',sev:'ERROR',msg:`Deve ter 5 dígitos, encontrado "${p(ln,24,28)}"`}],'5 dígitos (zeros para Conta Pagamento — usar Seg.C)');
  CF(ctx,'11.3A DV Agência Favorecido (29)',29,29,ln,[{test:p(ln,29,29).length===1,sev:'WARN',msg:'DV deve ser informado (1 char) ou branco'}],'1 char ou branco');
  const cf=p(ln,30,41);
  CF(ctx,'12.3A Conta do Favorecido (30–41)',30,41,ln,[{test:/^\d{12}$/.test(cf),sev:'ERROR',msg:`Deve ter 12 dígitos, encontrado "${cf}"`}],'12 dígitos (zeros para Conta Pagamento — usar Seg.C)');
  CF(ctx,'13.3A DV Conta Favorecido (42)',42,42,ln,[{test:p(ln,42,42).trim().length>0||p(ln,24,28)==='00000',sev:'WARN',msg:'DV da conta deve ser informado'}],'1 caractere');
  CF(ctx,'14.3A DV Agência/Conta (43)',43,43,ln,[{test:p(ln,43,43).trim().length===1,sev:'WARN',msg:'DV combinado deve ser informado (1 char) ou branco'}],'1 char ou branco');
  CF(ctx,'15.3A Nome do Favorecido (44–73)',44,73,ln,[{test:p(ln,44,73).trim().length>0,sev:'ERROR',msg:'Nome do favorecido obrigatório — não pode ser vazio'}],'Alfanumérico, obrigatório, 30 chars');
  const dp=p(ln,94,101);
  CF(ctx,'17.3A Data do Pagamento (94–101)',94,101,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`Deve ser DDMMAAAA, encontrado "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA (ex: 15032025)');
  CF(ctx,'18.3A Tipo da Moeda (102–104)',102,104,ln,[{test:p(ln,102,104)==='BRL',sev:'WARN',msg:`Deve ser "BRL", encontrado "${p(ln,102,104)}"`}],'"BRL"','BRL');
  CF(ctx,'19.3A Quantidade de Moeda (105–119)',105,119,ln,[{test:/^\d{15}$/.test(p(ln,105,119)),sev:'WARN',msg:`Deve ter 15 dígitos (zeros para BRL), encontrado "${p(ln,105,119)}"`}],'000000000000000 (15 zeros para BRL)','000000000000000');
  const vp=p(ln,120,134);
  CF(ctx,'20.3A Valor do Pagamento (120–134)',120,134,ln,[
    {test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`Deve ter 15 dígitos 9(13)V2, encontrado "${vp}"`},
    {test:parseInt(vp,10)>0,sev:'WARN',msg:'Valor zerado — verifique se o pagamento é intencional'}
  ],'15 dígitos 9(13)V2 — últimos 2 são centavos');
  CF(ctx,'22.3A Data Real do Pagamento/Retorno (155–162)',155,162,ln,[{test:/^\d{8}$/.test(p(ln,155,162))||isBl(p(ln,155,162))||p(ln,155,162)==='00000000',sev:'WARN',msg:'Na remessa deve ser 00000000 (zeros) — campo do retorno'}],'00000000 na remessa / DDMMAAAA no retorno','00000000');
  // TED finalidade
  if(fo==='03'){
    CF(ctx,'26.3A Finalidade TED (220–224)',220,224,ln,[{test:/^\d{5}$/.test(p(ln,220,224))&&parseInt(p(ln,220,224),10)>0,sev:'WARN',msg:`Finalidade TED obrigatória para TED (Forma 03). Encontrado: "${p(ln,220,224)}". Use: 00005=Fornecedores 00010=Crédito em Conta`}],'5 dígitos: 00005=Fornecedores · 00010=Crédito em Conta · ver BCB');
    CF(ctx,'27.3A Código Finalidade Complementar (225–226)',225,226,ln,[{test:['CC','PP','  '].includes(p(ln,225,226)),sev:'WARN',msg:`Deve ser "CC"=Conta Corrente ou "PP"=Poupança. Encontrado: "${p(ln,225,226)}"`}],'"CC"=Conta Corrente / "PP"=Poupança (padrão: CC)','CC');
  }
  CF(ctx,'29.3A Aviso ao Favorecido (230)',230,230,ln,[{test:p(ln,230,230)==='0'||isBl(p(ln,230,230)),sev:'WARN',msg:`Santander usa "0" (sem aviso), encontrado "${p(ln,230,230)}"`}],'"0" — não emite aviso','0');
  CF(ctx,'30.3A Ocorrências p/ Retorno (231–240)',231,240,ln,[{test:isBl(p(ln,231,240))||/^0+$/.test(p(ln,231,240)),sev:'WARN',msg:'Deve ser brancos na remessa'}],'10 brancos na remessa','          ');
}

/* ── Segmento B (TED/Caixa/OP — dados complementares) ───────── */
function vSBnormal(ctx,ln){
  CF(ctx,'05.3B Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='B',sev:'ERROR',msg:`Deve ser "B", encontrado "${p(ln,14,14)}"`}],'"B"','B');
  CF(ctx,'06.3B Filler (15–17)',15,17,ln,[{test:isBl(p(ln,15,17)),sev:'WARN',msg:'Deve ser 3 brancos'}],'3 brancos','   ');
  const ti=p(ln,18,18);
  CF(ctx,'07.3B Tipo Inscrição Favorecido (18)',18,18,ln,[{test:['0','1','2'].includes(ti),sev:'WARN',msg:`Deve ser "0"=Isento "1"=CPF "2"=CNPJ, encontrado "${ti}"`}],'"0"=Isento / "1"=CPF / "2"=CNPJ');
  const ni=p(ln,19,32);
  CF(ctx,'08.3B CPF/CNPJ do Favorecido (19–32)',19,32,ln,[{test:!fmtInscr(ni,ti),sev:'WARN',msg:`${fmtInscr(ni,ti)}. Encontrado "${ni}"`}],'14 posições: CPF (dígitos) ou CNPJ numérico/alfanumérico, zeros à esquerda (G042)');
  {const dv=dvInscr(ni,ti);if(dv)ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[08.3B] ${dv}`});}
  CF(ctx,'17.3B Data de Vencimento (128–135)',128,135,ln,[{test:/^\d{8}$/.test(p(ln,128,135))||p(ln,128,135)==='00000000',sev:'WARN',msg:`DDMMAAAA ou zeros. Encontrado "${p(ln,128,135)}"`}],'DDMMAAAA ou 00000000','00000000');
  CF(ctx,'24.3B Aviso ao Favorecido (230)',230,230,ln,[{test:p(ln,230,230)==='0'||isBl(p(ln,230,230)),sev:'WARN',msg:`Deve ser "0" (Santander), encontrado "${p(ln,230,230)}"`}],'"0" (sem aviso)','0');
}

/* ── Segmento B (PIX por chave — G032 Forma de Iniciação) ───── */
function vSBpix(ctx,ln){
  CF(ctx,'05.3B-PIX Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='B',sev:'ERROR',msg:`Deve ser "B", encontrado "${p(ln,14,14)}"`}],'"B"','B');
  const tk=p(ln,15,16);
  CF(ctx,'06.3B-PIX Forma de Iniciação — G032 (15–16)',15,16,ln,[{test:['01','02','03','04','05'].includes(tk),sev:'ERROR',msg:`Código inválido: "${tk}". G032: 01=Telefone 02=E-mail 03=CPF/CNPJ 04=Chave Aleatória 05=Dados Bancários`}],'01=Telefone · 02=E-mail · 03=CPF/CNPJ · 04=Aleatória · 05=Dados Bancários');
  CF(ctx,'07.3B-PIX Uso Reservado Banco (17)',17,17,ln,[{test:isBl(p(ln,17,17)),sev:'WARN',msg:`Deve ser branco, encontrado "${p(ln,17,17)}"`}],'1 branco',' ');
  CF(ctx,'08.3B-PIX Tipo Inscrição Favorecido (18)',18,18,ln,[{test:['0','1','2'].includes(p(ln,18,18)),sev:'WARN',msg:`Deve ser "0","1" ou "2", encontrado "${p(ln,18,18)}"`}],'"0"=Não Inf / "1"=CPF / "2"=CNPJ');
  const ni=p(ln,19,32);
  const tiF=p(ln,18,18);
  CF(ctx,'09.3B-PIX CPF/CNPJ Favorecido (19–32)',19,32,ln,[{test:!fmtInscr(ni,tiF),sev:'WARN',msg:`${fmtInscr(ni,tiF)}. Encontrado "${ni}"`}],'14 posições: CPF (dígitos) ou CNPJ numérico/alfanumérico, zeros à esquerda (G042)');
  // G033 - TXID QR Code estático (opcional)
  CF(ctx,'10.3B-PIX Informação 10 — G033/TXID (33–67)',33,67,ln,[{test:p(ln,33,67).trim().length<=25||isBl(p(ln,33,67)),sev:'WARN',msg:'G033: para QR Code Estático, preencher com até 25 dígitos TXID (opcional). Se não usar, deixar branco.'}],'Opcional: TXID QR Code Estático (até 25 dígitos)');
  // Chave específica por tipo
  if(tk==='01'){
    const ch=p(ln,128,226).trim();
    CF(ctx,'Chave PIX Telefone — G035 (128–226)',128,226,ln,[
      {test:ch.length>0,sev:'ERROR',msg:'Chave telefone PIX deve estar nas posições 128-226 (G035)'},
      {test:!ch||/^\+\d{12,13}$/.test(ch),sev:'WARN',msg:`Formato esperado: +55DDxxxxxxxxx. Encontrado: "${ch}"`}
    ],'G035: +55DDxxxxxxxxx (ex: +5511987654321)');
  }
  if(tk==='02'){
    const ch=p(ln,128,226).trim();
    CF(ctx,'Chave PIX E-mail — G035 (128–226)',128,226,ln,[
      {test:ch.length>0,sev:'ERROR',msg:'Chave e-mail PIX deve estar nas posições 128-226 (G035)'},
      {test:!ch||/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(ch),sev:'WARN',msg:`Formato de e-mail inválido. Encontrado: "${ch}"`}
    ],'G035: e-mail válido (ex: pagamento@empresa.com.br)');
  }
  if(tk==='03'){
    const cpf=p(ln,19,32);
    CF(ctx,'Chave PIX CPF/CNPJ — posições 19-32 (G035)',19,32,ln,[{test:!fmtInscr(cpf,tiF)&&!/^0+$/.test(cpf),sev:'ERROR',msg:`Para tipo 03, posições 19-32 devem conter o CPF ou o CNPJ (numérico ou alfanumérico) do favorecido. Encontrado: "${cpf}"`}],'CPF/CNPJ nas posições 19-32 (G035/G042)');
  }
  if(tk==='04'){
    const ch=p(ln,128,226).trim();
    CF(ctx,'Chave PIX Aleatória — G035 (128–226)',128,226,ln,[
      {test:ch.length>0,sev:'ERROR',msg:'Chave aleatória PIX deve estar nas posições 128-226 (G035)'},
      {test:!ch||/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(ch),sev:'WARN',msg:`UUID esperado. Encontrado: "${ch}"`}
    ],'G035: UUID (xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx)');
  }
  if(tk==='05'){
    CF(ctx,'PIX Dados Bancários — Informação 12 / G035 (128–226)',128,226,ln,[{test:p(ln,128,226).trim().length>0,sev:'WARN',msg:'Para PIX Dados Bancários (05), preencher tipo conta: 01=CC 02=ContaPgto 03=Poupança (primeiros 2 chars)'}],'G035: tipo conta 01=CC/02=Pgto/03=Poupança nos primeiros 2 chars');
  }
  CF(ctx,'Uso Reservado Banco (227–232)',227,232,ln,[{test:isBl(p(ln,227,232)),sev:'WARN',msg:'Deve ser brancos'}],'6 brancos');
  CF(ctx,'Identificação ISPB — G030 (233–240)',233,240,ln,[{test:/^\d{8}$/.test(p(ln,233,240))||isBl(p(ln,233,240)),sev:'WARN',msg:'ISPB: 8 dígitos ou brancos (obrigatório quando Câmara=888)'}],'8 dígitos ISPB ou brancos');
}

/* ── Segmento C (Conta Pagamento / Interoperabilidade) ───────── */
function vSC(ctx,ln){
  CF(ctx,'05.3C Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='C',sev:'ERROR',msg:`Deve ser "C", encontrado "${p(ln,14,14)}"`}],'"C"','C');
  CF(ctx,'06.3C Filler (15–17)',15,17,ln,[{test:isBl(p(ln,15,17)),sev:'WARN',msg:'Deve ser 3 brancos'}],'3 brancos','   ');
  const cp=p(ln,128,147);
  CF(ctx,'Número Conta Pagamento Creditada — G003A (128–147)',128,147,ln,[{test:/^\d{20}$/.test(cp)&&parseInt(cp,10)>0,sev:'ERROR',msg:`Conta pagamento obrigatória — 20 dígitos não zeros. Encontrado: "${cp}"`}],'20 dígitos numéricos — número da conta de pagamento do favorecido');
  CF(ctx,'Filler (148–240)',148,240,ln,[{test:isBl(p(ln,148,240)),sev:'WARN',msg:'Deve ser brancos'}],'93 brancos');
}

/* ── Segmento J (Boletos) ───────────────────────────────────── */
function vSJ(ctx,ln,fo){
  CF(ctx,'05.3J Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='J',sev:'ERROR',msg:`Deve ser "J", encontrado "${p(ln,14,14)}"`}],'"J"','J');
  const cb=p(ln,18,61);
  CF(ctx,'08.3J Código de Barras (18–61)',18,61,ln,[{test:/^\d{44}$/.test(cb),sev:'ERROR',msg:`Deve ter 44 dígitos numéricos. Encontrado ${cb.trim().length} chars: "${cb.trim().slice(0,20)}..."`}],'44 dígitos numéricos (converter da linha digitável, sem DVs intermediários)');
  CF(ctx,'09.3J Nome do Beneficiário (62–91)',62,91,ln,[{test:p(ln,62,91).trim().length>0,sev:'ERROR',msg:'Nome do beneficiário obrigatório'}],'Alfanumérico, obrigatório, 30 chars');
  const dv=p(ln,92,99);
  CF(ctx,'10.3J Data do Vencimento (92–99)',92,99,ln,[{test:/^\d{8}$/.test(dv)||dv==='00000000',sev:'WARN',msg:`DDMMAAAA ou zeros. Encontrado: "${dv}"`}],'DDMMAAAA ou 00000000');
  CF(ctx,'11.3J Valor Nominal do Título (100–114)',100,114,ln,[{test:/^\d{15}$/.test(p(ln,100,114)),sev:'ERROR',msg:`Deve ter 15 dígitos 9(13)V2, encontrado "${p(ln,100,114)}"`}],'15 dígitos 9(13)V2, obrigatório');
  CF(ctx,'12.3J Valor Desconto+Abatimento (115–129)',115,129,ln,[{test:/^\d{15}$/.test(p(ln,115,129)),sev:'WARN',msg:`Deve ter 15 dígitos, encontrado "${p(ln,115,129)}"`}],'15 dígitos (zeros se não houver desconto)','000000000000000');
  CF(ctx,'13.3J Valor Multa+Juros (130–144)',130,144,ln,[{test:/^\d{15}$/.test(p(ln,130,144)),sev:'WARN',msg:`Deve ter 15 dígitos, encontrado "${p(ln,130,144)}"`}],'15 dígitos (zeros se não houver multa)','000000000000000');
  const dp=p(ln,145,152);
  CF(ctx,'14.3J Data do Pagamento (145–152)',145,152,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`Deve ser DDMMAAAA, encontrado "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA');
  const vp=p(ln,153,167);
  CF(ctx,'15.3J Valor do Pagamento (153–167)',153,167,ln,[
    {test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`Deve ter 15 dígitos 9(13)V2, encontrado "${vp}"`},
    {test:parseInt(vp,10)>0,sev:'WARN',msg:'Valor zerado — verifique'}
  ],'15 dígitos (valor final a pagar)');
  CF(ctx,'19.3J Código da Moeda (223–224)',223,224,ln,[{test:p(ln,223,224)==='09'||isBl(p(ln,223,224))||p(ln,223,224)==='00',sev:'WARN',msg:`Normalmente "09" (Real) ou zeros/brancos. Encontrado: "${p(ln,223,224)}"`}],'"09"=Real ou zeros/brancos');
  CF(ctx,'20.3J Ocorrências p/ Retorno (231–240)',231,240,ln,[{test:isBl(p(ln,231,240))||/^0+$/.test(p(ln,231,240)),sev:'WARN',msg:'Deve ser brancos na remessa'}],'10 brancos na remessa','          ');
}

/* ── Segmento J52 (Boletos — Pagador/Beneficiário) ──────────── */
function vSJ52(ctx,ln){
  CF(ctx,'05.J52 Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='J',sev:'ERROR',msg:`Deve ser "J", encontrado "${p(ln,14,14)}"`}],'"J" (segmento J52 é sub-registro do segmento J)','J');
  CF(ctx,'07.J52 Código Movimento Remessa (16–17)',16,17,ln,[{test:p(ln,16,17)==='00',sev:'WARN',msg:`Deve ser "00" (zeros). Encontrado: "${p(ln,16,17)}"`}],'"00" — zeros (G026)','00');
  CF(ctx,'08.J52 Identificação Registro (18–19)',18,19,ln,[{test:p(ln,18,19)==='52',sev:'ERROR',msg:`DEVE ser "52" — segmento J52 Santander. Encontrado: "${p(ln,18,19)}"`}],'"52" — obrigatório para identificar J52','52');
  // Pagador
  CF(ctx,'09.J52 Tipo Inscrição Pagador (20)',20,20,ln,[{test:['1','2'].includes(p(ln,20,20)),sev:'WARN',msg:`Deve ser "1"(CPF) ou "2"(CNPJ). Encontrado: "${p(ln,20,20)}"`}],'"1"=CPF / "2"=CNPJ');
  const tip=p(ln,20,20),nip=p(ln,21,35);
  CF(ctx,'10.J52 CPF/CNPJ do Pagador (21–35)',21,35,ln,[{test:!fmtInscr(nip,tip),sev:'WARN',msg:`${fmtInscr(nip,tip)}. Encontrado: "${nip}"`}],'15 posições, zeros à esquerda: CPF (dígitos) ou CNPJ numérico/alfanumérico (G027/G042)');
  CF(ctx,'11.J52 Nome do Pagador (36–75)',36,75,ln,[{test:p(ln,36,75).trim().length>0,sev:'WARN',msg:'Nome do pagador obrigatório (G027)'}],'Alfanumérico, obrigatório, 40 chars');
  // Beneficiário — OBRIGATÓRIO conforme Nova Plataforma de Cobrança
  const tib=p(ln,76,76);
  CF(ctx,'12.J52 Tipo Inscrição Beneficiário (76) ⚠ OBRIGATÓRIO',76,76,ln,[{test:['1','2'].includes(tib),sev:'ERROR',msg:`OBRIGATÓRIO: Deve ser "1"(CPF) ou "2"(CNPJ). Encontrado: "${tib}". Sem isso o Santander retorna código ZI!`}],'"1"=CPF / "2"=CNPJ — OBRIGATÓRIO (Nova Plataforma de Cobrança)');
  const cnpjb=p(ln,77,91);
  CF(ctx,'13.J52 CPF/CNPJ do Beneficiário (77–91) ⚠ OBRIGATÓRIO',77,91,ln,[
    {test:!fmtInscr(cnpjb,tib),sev:'ERROR',msg:`OBRIGATÓRIO: ${fmtInscr(cnpjb,tib)}. Encontrado: "${cnpjb}". Sem isso o Santander retorna código AT!`},
    {test:!/^0+$/.test(cnpjb),sev:'ERROR',msg:'CNPJ/CPF zerado — beneficiário obrigatório para QUALQUER valor de boleto (Santander)'}
  ],'15 posições — OBRIGATÓRIO para qualquer valor (Nova Plataforma): CPF ou CNPJ numérico/alfanumérico (G042). Retorno ZI/AT se ausente/divergente.');
  CF(ctx,'14.J52 Nome do Beneficiário (92–131)',92,131,ln,[{test:p(ln,92,131).trim().length>0,sev:'WARN',msg:'Nome do beneficiário deve ser informado (G028)'}],'Alfanumérico, 40 chars');
  // Sacador (cedente original) — opcional
  CF(ctx,'17.J52 Filler (188–240)',188,240,ln,[{test:isBl(p(ln,188,240)),sev:'WARN',msg:'Filler deve ser brancos'}],'53 brancos');
}

/* ── Segmento J52-PIX (QR Code Dinâmico — Devedor/Recebedor) ── */
function vSJ52pix(ctx,ln){
  CF(ctx,'05.J52-PIX Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='J',sev:'ERROR',msg:`Deve ser "J". Encontrado: "${p(ln,14,14)}"`}],'"J" — segmento J52-PIX é sub-registro do J','J');
  CF(ctx,'07.J52-PIX Código Movimento Remessa (16–17)',16,17,ln,[{test:p(ln,16,17)==='00',sev:'WARN',msg:`Deve ser "00". Encontrado: "${p(ln,16,17)}"`}],'"00" — zeros','00');
  CF(ctx,'08.J52-PIX Identificação Registro (18–19)',18,19,ln,[{test:p(ln,18,19)==='52',sev:'ERROR',msg:`Deve ser "52". Encontrado: "${p(ln,18,19)}"`}],'"52"','52');
  // Devedor (Pagador)
  CF(ctx,'09.J52-PIX Tipo Inscrição Devedor (20)',20,20,ln,[{test:['1','2'].includes(p(ln,20,20)),sev:'WARN',msg:`"1"=CPF ou "2"=CNPJ. Encontrado: "${p(ln,20,20)}"`}],'"1"=CPF / "2"=CNPJ (G027)');
  const cpf=p(ln,21,35);
  CF(ctx,'10.J52-PIX CPF/CNPJ Devedor/Pagador (21–35)',21,35,ln,[{test:!fmtInscr(cpf,p(ln,20,20))&&!/^0+$/.test(cpf),sev:'ERROR',msg:`CPF/CNPJ devedor obrigatório — VALIDADO pelo Santander no QR Code. Encontrado: "${cpf}"`}],'15 dígitos — validado contra dados do QR Code (G027)');
  CF(ctx,'11.J52-PIX Nome do Devedor/Pagador (36–75)',36,75,ln,[{test:p(ln,36,75).trim().length>0,sev:'ERROR',msg:'Nome do devedor/pagador obrigatório (G027)'}],'Alfanumérico, obrigatório, 40 chars');
  // Recebedor
  const tir=p(ln,76,76);
  CF(ctx,'12.J52-PIX Tipo Inscrição Recebedor (76)',76,76,ln,[{test:['0','1','2'].includes(tir),sev:'WARN',msg:`"0"=não valida, "1"=CPF, "2"=CNPJ. Encontrado: "${tir}"`}],'"0"=Sem validação / "1"=CPF / "2"=CNPJ (G040)');
  const cnpjr=p(ln,77,91);
  CF(ctx,'13.J52-PIX CPF/CNPJ Recebedor (77–91)',77,91,ln,[{test:tir==='0'?/^0+$/.test(cnpjr):!fmtInscr(cnpjr,tir),sev:'WARN',msg:tir==='0'?`Tipo "0" (sem validação de titularidade): preencher com zeros. Encontrado: "${cnpjr}"`:`${fmtInscr(cnpjr,tir)}. Encontrado: "${cnpjr}"`}],'15 posições (G040/G042). Se Tipo=0, zeros; se Tipo≠0, CPF ou CNPJ numérico/alfanumérico');
  CF(ctx,'14.J52-PIX Nome Recebedor (92–131)',92,131,ln,[{test:p(ln,92,131).trim().length>0,sev:'ERROR',msg:'Nome do recebedor/beneficiário obrigatório (G037)'}],'Alfanumérico, obrigatório, 40 chars');
  // URL/Chave PIX (Payload Location) — G041
  const url=p(ln,132,210).trim();
  CF(ctx,'15.J52-PIX URL/Chave Endereçamento — G041 (132–210)',132,210,ln,[
    {test:url.length>0,sev:'ERROR',msg:'URL do QR Code Dinâmico (Payload Location) obrigatória nas posições 132-210 (G041). Ex: pix.santander.com.br/qr/v2/cobv/UUID'},
    {test:!url||url.length<=79,sev:'WARN',msg:`URL muito longa (>79 chars). Encontrado ${url.length} chars.`}
  ],'G041: URL do QR Code Dinâmico. Ex: pix.santander.com.br/qr/v2/cobv/UUID (sem protocolo https://)');
  CF(ctx,'16.J52-PIX Filler (211–240)',211,240,ln,[{test:isBl(p(ln,211,240)),sev:'WARN',msg:'Deve ser brancos (30 chars)'}],'30 brancos');
}

/* ── Segmento J (PIX QR Code Dinâmico — Segmento J) ─────────── */
function vSJpixqr(ctx,ln){
  CF(ctx,'05.3J-PIX Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='J',sev:'ERROR',msg:`Deve ser "J". Encontrado: "${p(ln,14,14)}"`}],'"J"','J');
  const txid=p(ln,18,61).trim();
  CF(ctx,'08.3J-PIX TXID do QR Code — G036 (18–61)',18,61,ln,[{test:isBl(p(ln,18,61))||txid.length<=44,sev:'WARN',msg:'G036: não preencher na remessa — será retornado no arquivo de movimento (liquidação)'}],'G036: deixar em branco na remessa / retornado no arquivo de liquidação');
  CF(ctx,'09.3J-PIX Nome do Beneficiário — G037 (62–91)',62,91,ln,[{test:p(ln,62,91).trim().length>0,sev:'ERROR',msg:'Nome do beneficiário/recebedor obrigatório (G037) — será atualizado conforme QR Code no retorno'}],'Alfanumérico, obrigatório, 30 chars (G037)');
  const dv=p(ln,92,99);
  CF(ctx,'10.3J-PIX Data do Vencimento — G038 (92–99)',92,99,ln,[{test:dv==='00000000'||/^\d{8}$/.test(dv),sev:'WARN',msg:`G038: DDMMAAAA ou zeros. Encontrado: "${dv}"`}],'G038: DDMMAAAA ou 00000000');
  CF(ctx,'11.3J-PIX Valor Nominal — G038 (100–114)',100,114,ln,[{test:p(ln,100,114)==='000000000000000'||/^\d{15}$/.test(p(ln,100,114)),sev:'WARN',msg:'G038: normalmente zeros na remessa (preenchido no retorno se constar no QR Code)'}],'G038: zeros na remessa (informado no retorno se constar no QR Code)','000000000000000');
  CF(ctx,'12.3J-PIX Valor Desconto+Abatimento — G038 (115–129)',115,129,ln,[{test:/^\d{15}$/.test(p(ln,115,129)),sev:'WARN',msg:`15 dígitos (zeros). Encontrado: "${p(ln,115,129)}"`}],'G038: zeros na remessa','000000000000000');
  CF(ctx,'13.3J-PIX Valor Multa+Juros — G038 (130–144)',130,144,ln,[{test:/^\d{15}$/.test(p(ln,130,144)),sev:'WARN',msg:`15 dígitos (zeros). Encontrado: "${p(ln,130,144)}"`}],'G038: zeros na remessa','000000000000000');
  const dp=p(ln,145,152);
  CF(ctx,'14.3J-PIX Data do Pagamento (145–152)',145,152,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`DDMMAAAA obrigatório. Encontrado: "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA — data em que o QR Code deve ser pago');
  const vp=p(ln,153,167);
  CF(ctx,'15.3J-PIX Valor do Pagamento — G039 (153–167)',153,167,ln,[{test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`15 dígitos. Encontrado: "${vp}"`}],'G039: zeros=paga pelo valor do QR Code; valor≠zeros=validado contra o QR Code');
  CF(ctx,'16.3J-PIX Qtd. Moeda (168–182)',168,182,ln,[{test:p(ln,168,182)==='000000000000000',sev:'WARN',msg:'Deve ser 15 zeros'}],'000000000000000 (ZEROS)','000000000000000');
  CF(ctx,'19.3J-PIX Código da Moeda (223–224)',223,224,ln,[{test:p(ln,223,224)==='00'||isBl(p(ln,223,224)),sev:'WARN',msg:`Deve ser "00" ou brancos (ZEROS). Encontrado: "${p(ln,223,224)}"`}],'"00" (ZEROS)','00');
}

/* ── Segmento N (Tributos sem código de barras) ─────────────── */
function vSN(ctx,ln){
  CF(ctx,'05.3N Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='N',sev:'ERROR',msg:`Deve ser "N". Encontrado: "${p(ln,14,14)}"`}],'"N"','N');
  CF(ctx,'10.3N Nome do Contribuinte (58–87)',58,87,ln,[{test:p(ln,58,87).trim().length>0,sev:'ERROR',msg:'Nome do contribuinte obrigatório'}],'Alfanumérico, obrigatório');
  const dp=p(ln,88,95);
  CF(ctx,'11.3N Data do Pagamento (88–95)',88,95,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`DDMMAAAA obrigatório. Encontrado: "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA');
  const vp=p(ln,96,110);
  CF(ctx,'12.3N Valor Total do Pagamento (96–110)',96,110,ln,[
    {test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`15 dígitos 9(13)V2. Encontrado: "${vp}"`},
    {test:parseInt(vp,10)>0,sev:'WARN',msg:'Valor zerado'}
  ],'15 dígitos 9(13)V2 (G022)');
  const ct=p(ln,133,134).trim();
  const tiposTrib={'16':'DARF Normal','17':'GPS','25':'IPVA','26':'Licenciamento','27':'DPVAT'};
  if(ct&&tiposTrib[ct])ctx.iss.push({line:ctx.ln,sev:'OK',seg:ctx.seg,msg:`[12.3N] Tipo de tributo identificado: "${ct}" = ${tiposTrib[ct]}`});
  else if(ct)ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[12.3N] Código de identificação tributo "${ct}" não mapeado (pos 133-134)`});
  // Validações específicas por tributo
  if(ct==='17'){// GPS
    CF(ctx,'N1.GPS Código da Receita (111–116)',111,116,ln,[{test:/^\d{6}$/.test(p(ln,111,116)),sev:'ERROR',msg:`6 dígitos. Encontrado: "${p(ln,111,116)}"`}],'6 dígitos (código receita INSS — N001)');
    CF(ctx,'N1.GPS Tipo ID Contribuinte (117–118)',117,118,ln,[{test:/^\d{2}$/.test(p(ln,117,118)),sev:'ERROR',msg:`2 dígitos. Encontrado: "${p(ln,117,118)}"`}],'2 dígitos (1=CPF 2=CNPJ 3=NIT/PIS 4=CEI — N003)');
    CF(ctx,'N1.GPS Competência MMAAAA (135–140)',135,140,ln,[{test:/^\d{6}$/.test(p(ln,135,140)),sev:'ERROR',msg:`MMAAAA obrigatório. Encontrado: "${p(ln,135,140)}"`}],'MMAAAA (N005)');
    CF(ctx,'N1.GPS Valor Previsto INSS (141–155)',141,155,ln,[{test:/^\d{15}$/.test(p(ln,141,155)),sev:'ERROR',msg:`15 dígitos. Encontrado: "${p(ln,141,155)}"`}],'15 dígitos (centavos)');
  } else if(ct==='16'){// DARF Normal
    CF(ctx,'N2.DARF Código da Receita (111–116)',111,116,ln,[{test:/^\d{6}$/.test(p(ln,111,116)),sev:'ERROR',msg:`6 dígitos. Encontrado: "${p(ln,111,116)}"`}],'6 dígitos (N001)');
    CF(ctx,'N2.DARF Período de Apuração (135–142)',135,142,ln,[{test:/^\d{8}$/.test(p(ln,135,142)),sev:'ERROR',msg:`DDMMAAAA. Encontrado: "${p(ln,135,142)}"`}],'DDMMAAAA');
    CF(ctx,'N2.DARF Número de Referência (143–159)',143,159,ln,[{test:/^\d{17}$/.test(p(ln,143,159)),sev:'ERROR',msg:`17 dígitos obrigatórios. Encontrado: "${p(ln,143,159)}"`}],'17 dígitos numéricos (obrigatório)');
    CF(ctx,'N2.DARF Valor Principal (160–174)',160,174,ln,[{test:/^\d{15}$/.test(p(ln,160,174)),sev:'ERROR',msg:`15 dígitos. Encontrado: "${p(ln,160,174)}"`}],'15 dígitos (centavos)');
    CF(ctx,'N2.DARF Data de Vencimento (205–212)',205,212,ln,[{test:/^\d{8}$/.test(p(ln,205,212))||p(ln,205,212)==='00000000',sev:'WARN',msg:`DDMMAAAA ou zeros. Encontrado: "${p(ln,205,212)}"`}],'DDMMAAAA ou 00000000');
  } else if(['22','23','24'].includes(ct)){// GARE-SP: serviço excluído na V11.7
    ctx.iss.push({line:ctx.ln,sev:'ERROR',seg:ctx.seg,msg:`[12.3N] Tributo "${ct}" (GARE-SP) foi excluído na V11.7: o Santander não aceita mais esse pagamento`});
  } else if(ct==='25'||ct==='26'||ct==='27'){// IPVA/Licenciamento/DPVAT
    CF(ctx,'N5/N6/N7 Código Receita (111–116)',111,116,ln,[{test:isBl(p(ln,111,116))||/^\d{6}$/.test(p(ln,111,116)),sev:'WARN',msg:'Para IPVA/DPVAT/Licenciamento preencher com zeros (N001)'}],'Zeros para IPVA/DPVAT/Licenciamento','000000');
    CF(ctx,'N5/N6/N7 Ano Base/Exercício (135–138)',135,138,ln,[{test:/^\d{4}$/.test(p(ln,135,138)),sev:'ERROR',msg:`AAAA obrigatório. Encontrado: "${p(ln,135,138)}"`}],'AAAA — ano base');
    CF(ctx,'N5/N6/N7 RENAVAM 9 dígitos (139–147)',139,147,ln,[{test:/^\d{9}$/.test(p(ln,139,147)),sev:'WARN',msg:`9 dígitos RENAVAM. Encontrado: "${p(ln,139,147)}"`}],'9 dígitos (N015) — ou usar Novo RENAVAM (11 dígitos pos 163-174)');
    const uf=p(ln,148,149).trim();
    CF(ctx,'N5/N6/N7 Unidade da Federação (148–149)',148,149,ln,[{test:['SP','PR','MG','RS'].includes(uf),sev:'WARN',msg:`UF deve ser SP, PR ou MG. Encontrado: "${uf}". Código "AJ" no retorno se UF inválida.`}],'SP, PR ou MG (N008). Padrão: SP se não informado');
  }
}

/* ── Segmento O (Tributos/Concessionárias com código de barras) */
function vSO(ctx,ln){
  CF(ctx,'05.3O Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='O',sev:'ERROR',msg:`Deve ser "O". Encontrado: "${p(ln,14,14)}"`}],'"O"','O');
  const cb=p(ln,18,61);
  CF(ctx,'08.3O Código de Barras (18–61)',18,61,ln,[{test:cb.trim().length>0&&cb.trim().length<=44,sev:'ERROR',msg:`Código de barras obrigatório — 44 chars. Encontrado ${cb.trim().length} chars.`}],'Código de barras: 44 chars alfanuméricos (N002)');
  CF(ctx,'09.3O Nome Concessionária/Órgão Público (62–91)',62,91,ln,[{test:p(ln,62,91).trim().length>0,sev:'ERROR',msg:'Nome da concessionária/órgão público obrigatório'}],'Alfanumérico, obrigatório, 30 chars');
  CF(ctx,'10.3O Data de Vencimento (92–99)',92,99,ln,[{test:/^\d{8}$/.test(p(ln,92,99))||p(ln,92,99)==='00000000',sev:'WARN',msg:`DDMMAAAA ou zeros. Encontrado: "${p(ln,92,99)}"`}],'DDMMAAAA ou 00000000');
  const dp=p(ln,100,107);
  CF(ctx,'11.3O Data do Pagamento (100–107)',100,107,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`DDMMAAAA obrigatório. Encontrado: "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA');
  const vp=p(ln,108,122);
  CF(ctx,'12.3O Valor Total do Pagamento (108–122)',108,122,ln,[
    {test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`15 dígitos 9(13)V2. Encontrado: "${vp}"`},
    {test:parseInt(vp,10)>0,sev:'WARN',msg:'Valor zerado'}
  ],'15 dígitos 9(13)V2 (G022)');
  CF(ctx,'15.3O Filler (163–230)',163,230,ln,[{test:isBl(p(ln,163,230)),sev:'WARN',msg:'Deve ser brancos'}],'68 brancos');
}

/* ── Segmento I (OCT — Ordem de Crédito por Teleprocessamento) */
function vSI(ctx,ln){
  CF(ctx,'05.3I Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='I',sev:'ERROR',msg:`Deve ser "I". Encontrado: "${p(ln,14,14)}"`}],'"I"','I');
  const tm=p(ln,15,15);
  CF(ctx,'06.3I Tipo de Movimento (15)',15,15,ln,[{test:['0','5','9'].includes(tm),sev:'WARN',msg:`0=Inclusão 5=Alteração 9=Exclusão. Encontrado: "${tm}"`}],'"0"=Inclusão','0');
  CF(ctx,'08.3I Código da OCT (18–32)',18,32,ln,[{test:/^\d{15}$/.test(p(ln,18,32))||isBl(p(ln,18,32)),sev:'WARN',msg:'15 dígitos ou brancos (opcional para OCT padrão — sistema gera; obrigatório para OCT identificada — G024)'}],'15 dígitos ou brancos (G024)');
  CF(ctx,'09.3I Descrição do Remetente (33–72)',33,72,ln,[{test:p(ln,33,72).trim().length>0,sev:'ERROR',msg:'Descrição do remetente obrigatória'}],'Alfanumérico, obrigatório, 40 chars');
  CF(ctx,'10.3I Descrição da Finalidade (73–112)',73,112,ln,[{test:p(ln,73,112).trim().length>0,sev:'WARN',msg:'Descrição da finalidade obrigatória para OCT identificada (G025)'}],'Alfanumérico, 40 chars (G025 — obrigatório para OCT identificada)');
  const vp=p(ln,113,127);
  CF(ctx,'11.3I Valor do Pagamento (113–127)',113,127,ln,[
    {test:/^\d{15}$/.test(vp),sev:'ERROR',msg:`15 dígitos 9(13)V2. Encontrado: "${vp}"`},
    {test:parseInt(vp,10)>0,sev:'WARN',msg:'Valor zerado'}
  ],'15 dígitos 9(13)V2');
  const dp=p(ln,128,135);
  CF(ctx,'12.3I Data do Pagamento (128–135)',128,135,ln,[
    {test:/^\d{8}$/.test(dp),sev:'ERROR',msg:`DDMMAAAA obrigatório. Encontrado: "${dp}"`},
    {test:!(/^\d{8}$/.test(dp))||chkDt(dp).ok,sev:'ERROR',msg:/^\d{8}$/.test(dp)?chkDt(dp).msg||'':''}
  ].filter(c=>c.msg!==''),'DDMMAAAA');
  CF(ctx,'15.3I Código do Convênio Cobrança PSK (176–184)',176,184,ln,[{test:/^\d{9}$/.test(p(ln,176,184)),sev:'ERROR',msg:`9 dígitos obrigatórios. Encontrado: "${p(ln,176,184)}"`}],'9 dígitos — código PSK obrigatório (exclusivo Santander OCT)');
  CF(ctx,'16.3I Filler (185–230)',185,230,ln,[{test:isBl(p(ln,185,230)),sev:'WARN',msg:'Deve ser brancos'}],'46 brancos');
}

/* ── Segmento W (FGTS/Tributos complementar) ────────────────── */
function vSW(ctx,ln){
  CF(ctx,'05.3W Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='W',sev:'ERROR',msg:`Deve ser "W". Encontrado: "${p(ln,14,14)}"`}],'"W"','W');
  CF(ctx,'06.3W Número Seq. Registro Complementar (15)',15,15,ln,[{test:/^\d$/.test(p(ln,15,15)),sev:'WARN',msg:`1 dígito. Encontrado: "${p(ln,15,15)}"`}],'1 dígito numérico');
  CF(ctx,'07.3W Identifica Uso das Informações (16)',16,16,ln,[{test:['1','9'].includes(p(ln,16,16)),sev:'WARN',msg:`"1"=para empresa "9"=info complementar tributo. Encontrado: "${p(ln,16,16)}"`}],'"1"=empresa / "9"=tributo (N006)');
  // W1 - FGTS por código de barras
  const idf=p(ln,177,178);
  if(idf==='01'){
    CF(ctx,'W1.FGTS Identificador do Tributo (177–178)',177,178,ln,[{test:p(ln,177,178)==='01',sev:'WARN',msg:'Deve ser "01" para FGTS por código de barras'}],'"01"','01');
    CF(ctx,'W1.FGTS Código da Receita (179–184)',179,184,ln,[{test:/\S{6}/.test(p(ln,179,184)),sev:'ERROR',msg:'6 chars obrigatórios (N001)'}],'6 chars (N001)');
    CF(ctx,'W1.FGTS Identificador FGTS (201–216)',201,216,ln,[{test:p(ln,201,216).trim().length>0,sev:'ERROR',msg:'Identificador FGTS obrigatório (16 chars) — convênios 0181/418/604'}],'16 chars — obrigatório para convênio FGTS 0181');
    CF(ctx,'W1.FGTS Lacre Conectividade Social (217–225)',217,225,ln,[{test:p(ln,217,225).trim().length>0,sev:'ERROR',msg:'Lacre do Conectividade Social obrigatório (9 chars)'}],'9 chars obrigatório');
    CF(ctx,'W1.FGTS Dígito do Lacre (226–227)',226,227,ln,[{test:p(ln,226,227).trim().length>0,sev:'ERROR',msg:'Dígito do lacre obrigatório (2 chars)'}],'2 chars obrigatório');
  }
}

/* ── Segmento Z (Autenticação — somente Retorno) ────────────── */
function vSZ(ctx,ln){
  CF(ctx,'05.3Z Código Segmento (14)',14,14,ln,[{test:p(ln,14,14).toUpperCase()==='Z',sev:'ERROR',msg:`Deve ser "Z". Encontrado: "${p(ln,14,14)}"`}],'"Z"','Z');
  CF(ctx,'06.3Z Autenticação do Pagamento (15–78)',15,78,ln,[{test:p(ln,15,78).trim().length>0,sev:'WARN',msg:'Campo de autenticação vazio no retorno — verifique se contratou o serviço de autenticação'}],'64 chars alfanuméricos — gerado pelo banco no retorno');
  CF(ctx,'07.3Z Protocolo do Pagamento (79–103)',79,103,ln,[{test:p(ln,79,103).trim().length>0,sev:'WARN',msg:'Protocolo do pagamento vazio'}],'25 chars alfanuméricos — gerado pelo banco no retorno');
}

/* ── Trailer de Lote (Tipo 5) ───────────────────────────────── */
function vTL(ctx,ln,regs,soma){
  CF(ctx,'01.5 Código do Banco (1–3)',1,3,ln,[{test:p(ln,1,3)===BANCO,sev:'ERROR',msg:`Deve ser "${BANCO}", encontrado "${p(ln,1,3)}"`}],'"033"',BANCO);
  CF(ctx,'03.5 Tipo de Registro (8)',8,8,ln,[{test:p(ln,8,8)==='5',sev:'ERROR',msg:`Deve ser "5", encontrado "${p(ln,8,8)}"`}],'"5"','5');
  CF(ctx,'04.5 Filler (9–17)',9,17,ln,[{test:isBl(p(ln,9,17)),sev:'WARN',msg:'9 brancos'}],'9 brancos','         ');
  const qr=parseInt(p(ln,18,23),10)||0;const qe=regs+2;const qrStr=p(ln,18,23);
  if(qr!==qe){
    ctx.iss.push({line:ctx.ln,sev:'ERROR',seg:ctx.seg,msg:`[05.5 Qtd. Registros] Informado: ${qr}, calculado: ${qe} (Header+Detalhes+Trailer)`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'05.5 Qtd. Registros do Lote (18–23)',pi:18,pf:23,esp:`${qe} (auto-calculado)`,enc:qrStr,st:'ERROR',det:`Calculado: Header(1) + Detalhes(${regs}) + Trailer(1) = ${qe}`,fix:String(qe).padStart(6,'0')});
  } else {
    ctx.iss.push({line:ctx.ln,sev:'OK',seg:ctx.seg,msg:`[05.5 Qtd. Registros] Correto: ${qr}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'05.5 Qtd. Registros do Lote (18–23)',pi:18,pf:23,esp:`${qe}`,enc:qrStr,st:'OK',det:'',fix:null});
  }
  const si=parseInt(p(ln,24,41),10)||0;const siStr=p(ln,24,41);
  if(si!==soma&&soma>0){
    ctx.iss.push({line:ctx.ln,sev:'WARN',seg:ctx.seg,msg:`[06.5 Somatório] Informado: ${si}, calculado: ${soma}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'06.5 Somatória dos Valores (24–41)',pi:24,pf:41,esp:`${soma} (auto-calculado, centavos 9(16)V2)`,enc:siStr,st:'WARN',det:`Soma calculada: ${soma}`,fix:String(soma).padStart(18,'0')});
  } else {
    ctx.iss.push({line:ctx.ln,sev:'OK',seg:ctx.seg,msg:`[06.5 Somatório] Correto ou não verificado: ${si}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'06.5 Somatória dos Valores (24–41)',pi:24,pf:41,esp:`${soma}`,enc:siStr,st:'OK',det:'',fix:null});
  }
  CF(ctx,'07.5 Somatória Qtd. Moeda (42–59)',42,59,ln,[{test:/^\d{18}$/.test(p(ln,42,59)),sev:'WARN',msg:`18 dígitos (zeros para BRL). Encontrado: "${p(ln,42,59)}"`}],'18 dígitos — zeros para pagamentos em BRL 9(13)V5');
  CF(ctx,'08.5 Número Aviso de Débito (60–65)',60,65,ln,[{test:/^\d{6}$/.test(p(ln,60,65))||p(ln,60,65)==='000000',sev:'WARN',msg:`6 dígitos ou zeros na remessa. Encontrado: "${p(ln,60,65)}"`}],'Zeros na remessa / número gerado pelo banco no retorno (G020)','000000');
  CF(ctx,'09.5 Filler (66–230)',66,230,ln,[{test:isBl(p(ln,66,230)),sev:'WARN',msg:'Deve ser brancos'}],'165 brancos');
  CF(ctx,'10.5 Ocorrências p/ Retorno (231–240)',231,240,ln,[{test:isBl(p(ln,231,240))||/^0+$/.test(p(ln,231,240)),sev:'WARN',msg:'Brancos na remessa'}],'10 brancos na remessa');
}

/* ── Trailer de Arquivo (Tipo 9) ────────────────────────────── */
function vTA(ctx,ln,tL,tR){
  CF(ctx,'01.9 Código do Banco (1–3)',1,3,ln,[{test:p(ln,1,3)===BANCO,sev:'ERROR',msg:`Deve ser "${BANCO}", encontrado "${p(ln,1,3)}"`}],'"033"',BANCO);
  CF(ctx,'02.9 Lote de Serviço (4–7)',4,7,ln,[{test:p(ln,4,7)==='9999',sev:'ERROR',msg:`Deve ser "9999", encontrado "${p(ln,4,7)}"`}],'"9999"','9999');
  CF(ctx,'03.9 Tipo de Registro (8)',8,8,ln,[{test:p(ln,8,8)==='9',sev:'ERROR',msg:`Deve ser "9", encontrado "${p(ln,8,8)}"`}],'"9"','9');
  CF(ctx,'04.9 Filler (9–17)',9,17,ln,[{test:isBl(p(ln,9,17)),sev:'WARN',msg:'Deve ser brancos'}],'9 brancos','         ');
  const qlStr=p(ln,18,23);const ql=parseInt(qlStr,10);
  if(ql!==tL){
    ctx.iss.push({line:ctx.ln,sev:'ERROR',seg:ctx.seg,msg:`[05.9 Qtd. Lotes] Informado: ${ql}, calculado: ${tL}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'05.9 Qtd. Lotes do Arquivo (18–23)',pi:18,pf:23,esp:`${tL} (auto-calculado)`,enc:qlStr,st:'ERROR',det:`Total de lotes encontrados: ${tL}`,fix:String(tL).padStart(6,'0')});
  } else {
    ctx.iss.push({line:ctx.ln,sev:'OK',seg:ctx.seg,msg:`[05.9 Qtd. Lotes] Correto: ${ql}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'05.9 Qtd. Lotes do Arquivo (18–23)',pi:18,pf:23,esp:`${tL}`,enc:qlStr,st:'OK',det:'',fix:null});
  }
  const qrStr=p(ln,24,29);const qr=parseInt(qrStr,10);
  if(qr!==tR){
    ctx.iss.push({line:ctx.ln,sev:'ERROR',seg:ctx.seg,msg:`[06.9 Qtd. Registros] Informado: ${qr}, calculado: ${tR}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'06.9 Qtd. Registros do Arquivo (24–29)',pi:24,pf:29,esp:`${tR} (auto-calculado)`,enc:qrStr,st:'ERROR',det:`Total de registros (tipos 0,1,3,5,9): ${tR}`,fix:String(tR).padStart(6,'0')});
  } else {
    ctx.iss.push({line:ctx.ln,sev:'OK',seg:ctx.seg,msg:`[06.9 Qtd. Registros] Correto: ${qr}`});
    ctx.fr.push({ln:ctx.ln,seg:ctx.seg,campo:'06.9 Qtd. Registros do Arquivo (24–29)',pi:24,pf:29,esp:`${tR}`,enc:qrStr,st:'OK',det:'',fix:null});
  }
  CF(ctx,'07.9 Filler (30–240)',30,240,ln,[{test:isBl(p(ln,30,240)),sev:'WARN',msg:'Deve ser brancos (211 chars)'}],'211 brancos');
}

/* ═══════════════════════════════════════════════════════════
   ENGINE DE VALIDAÇÃO PRINCIPAL
   ═══════════════════════════════════════════════════════════ */
function validate(lines){
  const iss=[],fr=[],recs=[];
  let lotsOpen=0,loteCur=0,regsInLote=0,somaLote=0,totalRegs=0,totalLotes=0,seqLote=1,seqReg=0;
  let hdrFound=false,trlFound=false,loteForma='',loteTipoS='';
  const movLote={};
  const addI=(ln,sev,seg,msg)=>iss.push({line:ln,sev,seg,msg});
  if(!lines.length){addI(0,'ERROR','ARQUIVO','Arquivo vazio.');return{iss,fr,recs};}

  lines.forEach((raw,idx)=>{
    const ln=idx+1;const line=raw.padEnd(240,' ');
    if(raw.length!==240&&raw.length>0)addI(ln,'ERROR','ESTRUTURA',`Linha ${ln} tem ${raw.length} chars (esperado: 240). CNAB240 = exatamente 240 bytes + CRLF.`);
    const rt=p(line,8,8);

    if(rt==='0'){
      hdrFound=true;
      if(idx!==0)addI(ln,'ERROR','HEADER ARQ','Header do arquivo deve ser a primeira linha.');
      totalRegs++;
      if(p(line,1,3)!==BANCO)addI(ln,'ERROR','HEADER ARQ',`Código do banco "${p(line,1,3)}" diverge de "${BANCO}" (Santander).`);
      const ctx={iss,fr,ln,seg:'HEADER ARQ'};vHA(ctx,line);
      recs.push({ln,desc:`Header do Arquivo · Santander 033 · Layout v${p(line,164,166)} · ${p(line,143,143)==='1'?'Remessa':'Retorno'} · ${p(line,73,102).trim()}`,ok:true});

    } else if(rt==='1'){
      totalRegs++;
      const lN=parseInt(p(line,4,7),10);
      if(lN!==seqLote)addI(ln,'ERROR','HEADER LOTE',`Lote fora de sequência: "${p(line,4,7)}" (esperado: ${String(seqLote).padStart(4,'0')})`);
      if(p(line,1,3)!==BANCO)addI(ln,'ERROR','HEADER LOTE',`Código banco "${p(line,1,3)}" deve ser "${BANCO}".`);
      lotsOpen++;totalLotes++;loteCur=lN;seqLote++;seqReg=0;regsInLote=0;somaLote=0;movLote[lN]=0;
      const ctx={iss,fr,ln,seg:`HEADER LOTE #${String(lN).padStart(4,'0')}`};
      const r=vHL(ctx,line);loteTipoS=r.ts;loteForma=r.fo;
      const descForma={
        '01':'CC','03':'TED','05':'Poupança','10':'OP/Recibo','11':'Tributos+CB','16':'DARF','17':'GPS',
        '20':'Caixa','22':'GARE ICMS (excluído V11.7)','23':'GARE DR (excluído V11.7)','24':'GARE ITCMD (excluído V11.7)','25':'IPVA','26':'Licenciamento',
        '27':'DPVAT','30':'Boleto Santander','31':'Boleto Outros Bancos','35':'OCT','45':'PIX','47':'PIX QR'
      }[loteForma]||loteForma;
      recs.push({ln,desc:`Header Lote #${p(line,4,7)} · Tipo Serviço: ${loteTipoS} · Forma: ${loteForma} (${descForma})`,ind:1,ok:tsValidos(loteTipoS)});

    } else if(rt==='5'&&p(line,4,7)!=='9999'){
      totalRegs++;
      if(p(line,4,7)!==String(loteCur).padStart(4,'0'))addI(ln,'ERROR','TRAILER LOTE',`Lote "${p(line,4,7)}" diverge do lote aberto "${String(loteCur).padStart(4,'0')}".`);
      lotsOpen--;
      const ctx={iss,fr,ln,seg:`TRAILER LOTE #${p(line,4,7)}`};
      vTL(ctx,line,regsInLote,somaLote);
      recs.push({ln,desc:`Trailer Lote #${p(line,4,7)} · Registros calculados: ${regsInLote+2}`,ind:1,ok:true});

    } else if(rt==='9'){
      trlFound=true;totalRegs++;
      if(ln!==lines.length)addI(ln,'WARN','TRAILER ARQ','Trailer não é a última linha do arquivo.');
      if(p(line,4,7)!=='9999')addI(ln,'ERROR','TRAILER ARQ',`Lote deve ser "9999", encontrado "${p(line,4,7)}".`);
      if(lotsOpen!==0)addI(ln,'ERROR','TRAILER ARQ',`${lotsOpen} lote(s) sem trailer correspondente.`);
      const ctx={iss,fr,ln,seg:'TRAILER ARQ'};
      vTA(ctx,line,totalLotes,totalRegs);
      recs.push({ln,desc:`Trailer do Arquivo · Lotes: ${parseInt(p(line,18,23),10)} · Registros: ${parseInt(p(line,24,29),10)}`,ok:true});

    } else if(rt==='3'){
      totalRegs++;regsInLote++;seqReg++;movLote[loteCur]=(movLote[loteCur]||0)+1;
      const sc=p(line,14,14).toUpperCase();
      const sr=parseInt(p(line,9,13),10);
      if(sr!==seqReg)addI(ln,'ERROR',`SEG ${sc}`,`Seq: ${sr} (esperado: ${seqReg}). Sequencial deve iniciar em 00001 em cada lote.`);
      if(p(line,1,3)!==BANCO)addI(ln,'ERROR',`SEG ${sc}`,`Código banco "${p(line,1,3)}" deve ser "${BANCO}".`);
      const ctx={iss,fr,ln,seg:`SEG ${sc}`};

      if(sc==='A'){
        vSA(ctx,line,loteForma);
        somaLote+=parseInt(p(line,120,134),10)||0;
        const tipoDesc={'01':'CC','03':'TED','05':'Poupança','10':'OP','20':'Caixa','45':'PIX chave/dados','47':'PIX QR Estático'}[loteForma]||loteForma;
        recs.push({ln,desc:`Seg. A — ${tipoDesc} · Favorecido: ${p(line,44,73).trim()} · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='B'){
        // Detecta se é PIX (por forma de iniciação G032) ou TED/CC normal (por filler)
        const isPix=['01','02','03','04','05'].includes(p(line,15,16));
        if(isPix){
          vSBpix(ctx,line);
          const tk=p(line,15,16);
          const tkDesc={'01':'Telefone','02':'E-mail','03':'CPF/CNPJ','04':'Chave Aleatória','05':'Dados Bancários'}[tk]||tk;
          recs.push({ln,desc:`Seg. B PIX — Iniciação: ${tk} (${tkDesc}) · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
        } else {
          vSBnormal(ctx,line);
          recs.push({ln,desc:`Seg. B — Dados Complementares (TED/Caixa/OP) · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
        }

      } else if(sc==='C'){
        vSC(ctx,line);
        recs.push({ln,desc:`Seg. C — Conta de Pagamento / Interoperabilidade · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='J'){
        const id=p(line,18,19);
        if(id==='52'){
          // J52-PIX QR Dinâmico: verifica URL no campo 132-210
          const url=p(line,132,210).trim();
          if(url.length>5||loteForma==='47'){
            vSJ52pix(ctx,line);
            recs.push({ln,desc:`Seg. J52-PIX QR Code Dinâmico · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
          } else {
            vSJ52(ctx,line);
            recs.push({ln,desc:`Seg. J52 — Pagador/Beneficiário Boleto · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
          }
        } else {
          // Segmento J normal: Boleto ou PIX QR Dinâmico
          if(loteForma==='47'){
            vSJpixqr(ctx,line);
            somaLote+=parseInt(p(line,153,167),10)||0;
            recs.push({ln,desc:`Seg. J — PIX QR Code Dinâmico · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
          } else {
            vSJ(ctx,line,loteForma);
            somaLote+=parseInt(p(line,153,167),10)||0;
            recs.push({ln,desc:`Seg. J — Boleto ${loteForma==='30'?'Santander':'Outros Bancos'} · Beneficiário: ${p(line,62,91).trim()} · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
          }
        }

      } else if(sc==='N'){
        vSN(ctx,line);
        somaLote+=parseInt(p(line,96,110),10)||0;
        const ct=p(line,133,134).trim();
        const dn={'16':'DARF Normal','17':'GPS','22':'GARE SP ICMS (excluído V11.7)','23':'GARE SP DR (excluído V11.7)','24':'GARE SP ITCMD (excluído V11.7)','25':'IPVA','26':'Licenciamento','27':'DPVAT'}[ct]||`Tributo(${ct})`;
        recs.push({ln,desc:`Seg. N — ${dn} · ${p(line,58,87).trim()} · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='O'){
        vSO(ctx,line);
        somaLote+=parseInt(p(line,108,122),10)||0;
        recs.push({ln,desc:`Seg. O — Tributos/Concess. c/ Código de Barras · ${p(line,62,91).trim()} · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='I'){
        vSI(ctx,line);
        somaLote+=parseInt(p(line,113,127),10)||0;
        recs.push({ln,desc:`Seg. I — OCT (Ordem de Crédito Teleprocessamento) · ${p(line,33,72).trim()} · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='W'){
        vSW(ctx,line);
        recs.push({ln,desc:`Seg. W — Informação Complementar Tributo/FGTS · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='Z'){
        vSZ(ctx,line);
        recs.push({ln,desc:`Seg. Z — Autenticação do Pagamento (Retorno) · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='G'){
        // DDA Sacado Eletrônico
        recs.push({ln,desc:`Seg. G — Captura Título DDA (Sacado Eletrônico) · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
        CF(ctx,'05.3G Código Segmento (14)',14,14,ln,[{test:p(line,14,14).toUpperCase()==='G',sev:'ERROR',msg:`Deve ser "G". Encontrado: "${p(line,14,14)}"`}],'"G"','G');
        CF(ctx,'08.3G Código de Barras (18–61)',18,61,ln,[{test:p(line,18,61).trim().length>0,sev:'WARN',msg:'Código de barras do título DDA'}],'44 chars — código de barras do título');
        CF(ctx,'09.3G Nome do Cedente (78–107)',78,107,ln,[{test:p(line,78,107).trim().length>0,sev:'ERROR',msg:'Nome do cedente obrigatório'}],'Alfanumérico, obrigatório, 30 chars');

      } else if(sc==='H'){
        recs.push({ln,desc:`Seg. H — Dados Complementares DDA · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});

      } else if(sc==='Y'){
        recs.push({ln,desc:`Seg. Y53 — Tipo de Pagamento DDA · Lote: ${p(line,4,7)} · Seq: ${String(sr).padStart(5,'0')}`,ind:2,ok:true});
        CF(ctx,'08.Y53 Identificação Registro Opcional (18–19)',18,19,line,[{test:p(line,18,19)==='53',sev:'WARN',msg:`Deve ser "53". Encontrado: "${p(line,18,19)}"`}],'"53"','53');

      } else {
        addI(ln,'WARN',`SEG ${sc}`,`Segmento desconhecido: "${sc}". Santander suporta: A, B, C, J, J52, N, O, I, W, Z, G, H, Y53.`);
        recs.push({ln,desc:`Seg. ${sc} — Desconhecido`,ind:2,ok:false});
      }

    } else if(rt!=='5'){
      addI(ln,'ERROR','ESTRUTURA',`Tipo de registro inválido: "${rt}" na linha ${ln} (válidos: 0, 1, 3, 5, 9).`);
    }
  });

  if(!hdrFound)addI(0,'ERROR','ARQUIVO','Header do arquivo (tipo 0) não encontrado — deve ser a primeira linha.');
  if(!trlFound)addI(0,'ERROR','ARQUIVO','Trailer do arquivo (tipo 9) não encontrado — deve ser a última linha.');
  if(lotsOpen>0)addI(0,'ERROR','ARQUIVO',`${lotsOpen} lote(s) sem trailer correspondente.`);
  return{iss,fr,recs};
}

function tsValidos(ts){return['03','20','22','23','29','50','60','70','75','80','90','98'].includes(ts);}

window.CNAB_REMESSA = window.CNAB_REMESSA || {};
window.CNAB_REMESSA['033'] = Object.assign({
    "codigo": "033",
    "nome": "Santander",
    "produto": "Pagamento a Fornecedores",
    "versao": "Banco 033 · YLEC_2403 V.11.7 · PIX · QR Code · OCT · TED · Boletos",
    "suporta": "Suporta arquivos .REM e .TXT de remessa Pagamento a Fornecedores Santander Codificação ASCII · Linhas de 240 bytes + CRLF · Banco 033 Suporta: CC · Poupança · TED · Caixa · OP · OCT · Boletos · Tributos · PIX (Chave, Dados Bancários, QR Code Dinâmico)",
    "cor": "#EC0000",
    "tinta": "#fff",
    "logo": "logos/Banco%20Santander%20Brasil%20S.A/santander-fundo-vermelho.svg",
    "pagina": "Validador_CNAB240_Santander.html",
    "nota": "<strong>Como usar a Inspeção de Campos — Santander CNAB240:</strong><br> Cada campo exibe a fita <span style=\"color:var(--er);font-weight:700\">atual</span> com os bytes do arquivo e a fita <span style=\"color:var(--ok);font-weight:700\">manual</span> conforme manual YLEC_2403 V.11.7 Santander. Células <span style=\"display:inline-block;width:10px;height:10px;background:var(--erb);border:1px solid var(--er);border-radius:2px;vertical-align:middle\"></span> são bytes errados; células <span style=\"display:inline-block;width:10px;height:10px;background:var(--okm);border:1px solid var(--ok);border-radius:2px;vertical-align:middle\"></span> são a correção.<br> <strong>Regras Santander:</strong> Código banco \"033\" · Layout versão \"060\" · J52 obrigatório com CNPJ/CPF do beneficiário · PIX QR Code Dinâmico usa Seg.J + J52-PIX · PIX por chave usa Seg.A + B (G032) · OCT usa Seg.I exclusivo Santander."
  }, { validar: validate });
})();
