import re, html, sys
p = sys.argv[1]
t = open(p, encoding='utf-8', errors='ignore').read()
t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S)
t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S)
t = re.sub(r'<[^>]+>', '\n', t)
t = html.unescape(t)
lines = [l.strip() for l in t.split('\n') if l.strip()]
skip = {'Products','Solutions','Resources','Pricing','Security','IP','Patent Search & Analysis','Novelty Search','FTO Search','Design FTO Search','Patent Drafting & OAR','SEP Assessment','Engineering','Tech Research & Engineering Solutions','Find Solutions with TRIZ','Life Sciences','Drug Discovery & Research','SAR Data Extraction','Lead Compound','Materials R&D','Materials Research & Development','Formulation','MCP Servers','REST APIs','Skill Hub','UI Widgets','Desktop','Beta','Featured Use Cases','Competitor Tech Research','Design Risk Screening','Cosmetic Formulation','Telecom SEP Claim Chart','Featured Guides','Patentability Search vs. FTO','Find Prior Art','Review FTO Evidence','Discover','Free AI Tools','Benchmark Reports','Blog & Insights','Support','Help Center','Community & Socials','LinkedIn','X','YouTube','Substack','Eureka','Latest GB Patents'}
out = [l for l in lines if l not in skip]
print('\n'.join(out[:int(sys.argv[2]) if len(sys.argv) > 2 else 90]))
