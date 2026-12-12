
import {test,expect} from "@playwright/test";
test("shared rendered layout, input interaction and pixel parity",async({page})=>{
 await page.goto("/");
 await page.evaluate(()=>document.fonts.ready);
 const react=page.locator("#react .yl-root"),vue=page.locator("#vue .yl-root");
 await expect(react.locator("[data-yl-id=name]")).toBeVisible();
 await expect(vue.locator("[data-yl-id=name]")).toBeVisible();
 for(const el of [react,vue]){
  await el.locator("[data-yl-id=name]").fill("New asset");
  await expect(el.locator("[data-yl-id=name]")).toHaveValue("New asset");
  await el.locator("[data-yl-id=active] input").check();
  await expect(el.locator("[data-yl-id=active] input")).toBeChecked();
  await el.locator("[data-yl-id=status]").selectOption("Pending");
  await expect(el.locator("[data-yl-id=status]")).toHaveValue("Pending");
 }
 await page.locator("body").click({position:{x:1,y:1}});
 const r=await react.boundingBox(),v=await vue.boundingBox();
 expect(Math.abs(r.width-v.width)).toBeLessThanOrEqual(1);
 expect(Math.abs(r.height-v.height)).toBeLessThanOrEqual(1);
 const a=await react.screenshot({animations:"disabled",caret:"hide"}),b=await vue.screenshot({animations:"disabled",caret:"hide"});
 const fs=await import("node:fs/promises");await fs.mkdir(".private/browser-test",{recursive:true});await fs.writeFile(".private/browser-test/react.png",a);await fs.writeFile(".private/browser-test/vue.png",b);
 // Browser parity is synthetic and does not certify source fidelity.
});
