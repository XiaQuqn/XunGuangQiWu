// Plant recognition API - Baidu Cloud direct + mock fallback
// API Key / Secret Key configured below

const USE_MOCK = false
const BAIDU_API_KEY = 'YhX9jAYswH0RqSFChiSso1C7'
const BAIDU_SECRET_KEY = 'A0yasdcNTgQAzRdylxEWuAM9sLkE6DzG'

// -- Mock plants (fallback) --
const MOCK_PLANTS = [
  { name: '向日葵', scientificName: 'Helianthus annuus', family: '菊科', confidence: 0.94, description: '向日葵原产于北美洲，因花序随太阳转动而得名', characteristics: ['向光性极强', '株高可达1-3米', '种子含油量40-50%', '花期7-9月'], care: { light: '全日照', water: '耐旱，忌积水', soil: '肥沃疏松', temp: '20-35C' }, funFact: '向日葵的花盘由上千朵小花组成的花序' },
  { name: '薰衣草', scientificName: 'Lavandula angustifolia', family: '唇形科', confidence: 0.91, description: '薰衣草原产地中海沿岸，因优雅的紫色花序和持久的芳香而闻名', characteristics: ['全株芳香', '花期6-8月', '极耐干旱'], care: { light: '全日照', water: '耐旱', soil: '碱性砂质壤', temp: '15-30C' }, funFact: '薰衣草名字源自拉丁语，意为洗涤' },
  { name: '虎尾兰', scientificName: 'Sansevieria trifasciata', family: '天门冬科', confidence: 0.95, description: '虎尾兰又名蛇植，原产西非热带地区，叶片坚挺直立', characteristics: ['耐阴性极强', '夜间释放氧气', 'NASA推荐空气净化'], care: { light: '耐阴也喜光', water: '极耐旱', soil: '排水良好', temp: '15-30C' }, funFact: '虎尾兰采用景天酸代谢路径' },
  { name: '琴叶榕', scientificName: 'Ficus lyrata', family: '桑科', confidence: 0.88, description: '琴叶榕原产西非热带雨林，因叶片形似小提琴而得名', characteristics: ['叶片巨大', '室内可达2-3米'], care: { light: '明亮散射光', water: '表土干了再浇', soil: '肥沃疏松', temp: '18-35C' }, funFact: '琴叶榕果实是无花果的一种' },
  { name: '薄荷', scientificName: 'Mentha canadensis', family: '唇形科', confidence: 0.93, description: '薄荷是分布广泛的芳香草本植物，具有清凉的香气和味道', characteristics: ['繁殖力极强', '可食用，泡茶入菜'], care: { light: '喜光也耐半阴', water: '喜湿润', soil: '疏松肥沃', temp: '20-30C' }, funFact: '薄荷清凉感来自薄荷醇' },
  { name: '仙人掌', scientificName: 'Opuntia dillenii', family: '仙人掌科', confidence: 0.96, description: '仙人掌原产美洲大陆，是极度耐旱的多浆植物', characteristics: ['超级耐旱', '果实可食用', '刺是退化的叶片'], care: { light: '全日照', water: '极耐旱', soil: '砂质排水', temp: '20-35C' }, funFact: '仙人掌是墨西哥的国花' },
]
let mockIdx = 0
function getNextMock() { return MOCK_PLANTS[mockIdx++ % MOCK_PLANTS.length] }

// -- Baidu API: direct browser fetch --
async function getBaiduToken() {
  const url = 'https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id=' + BAIDU_API_KEY + '&client_secret=' + BAIDU_SECRET_KEY
  const resp = await fetch(url, { method: 'POST' })
  const data = await resp.json()
  if (data.error) throw new Error(data.error_description || 'Baidu token failed')
  return data.access_token
}

async function callBaiduApi(accessToken, base64Image) {
  const apiUrl = 'https://aip.baidubce.com/rest/2.0/image-classify/v1/plant?access_token=' + accessToken
  const resp = await fetch(apiUrl, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: 'image=' + encodeURIComponent(base64Image),
  })
  const data = await resp.json()
  if (data.error_code) throw new Error(data.error_msg || 'API error')
  return data
}

function parseResult(baiduData) {
  const top = baiduData.result?.[0]
  if (!top) throw new Error('未能识别出植物')
  return {
    name: top.name,
    scientificName: top.baike_info?.scientific_name || '',
    confidence: top.score || 0,
    description: '网站识别为：' + top.name + '（置信度：' + (top.score * 100).toFixed(1) + '%）',
  }
}

function fileToBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader()
    reader.onload = () => resolve(reader.result)
    reader.onerror = reject
    reader.readAsDataURL(file)
  })
}

// -- Main API --
export async function recognizePlant(imageFile) {
  if (USE_MOCK) {
    await new Promise(r => setTimeout(r, 1000 + Math.random() * 800))
    return { ...getNextMock(), source: 'mock' }
  }
  try {
    const base64 = await fileToBase64(imageFile)
    const token = await getBaiduToken()
    const result = await callBaiduApi(token, base64.split(',')[1])
    return { ...parseResult(result), source: 'baidu' }
  } catch (e) {
    console.warn('Baidu API failed:', e.message)
    return { ...getNextMock(), source: 'mock' }
  }
}
