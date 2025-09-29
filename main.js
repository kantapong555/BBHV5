const startBtn = document.getElementById('start-scan');
const video = document.getElementById('video');
const captureBtn = document.getElementById('capture');
const canvas = document.getElementById('canvas');
const result = document.getElementById('result');

let stream;

// เปิดกล้อง
startBtn.addEventListener('click', async () => {
  try {
    // พยายามขอใช้กล้องหลังแบบ exact
    stream = await navigator.mediaDevices.getUserMedia({
      video: { facingMode: { exact: "environment" } },
      audio: false
    });
  } catch (err) {
    console.warn("ใช้ exact ไม่ได้ ลอง fallback:", err.message);

    // fallback -> ใช้ environment เฉยๆ
    try {
      stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "environment" },
        audio: false
      });
    } catch (err2) {
      alert("ไม่สามารถเปิดกล้องได้เลย: " + err2.message);
      return;
    }
  }

  // ถ้าได้ stream จริง ๆ
  video.srcObject = stream;
});

// ถ่ายรูป + ส่งไป backend
captureBtn.addEventListener('click', () => {
  if (!stream) return;

  const context = canvas.getContext('2d');
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;
  context.drawImage(video, 0, 0, canvas.width, canvas.height);

  // แปลง canvas เป็น Blob (ไฟล์รูป)
  canvas.toBlob(async (blob) => {
    const formData = new FormData();
    formData.append("file", blob, "capture.png");

    try {
      const res = await fetch("http://localhost:5000/predict", {
        method: "POST",
        body: formData
      });
      const data = await res.json();
      result.innerText = "ประเภทขยะ: " + data.class + 
                         " (ความมั่นใจ: " + (data.confidence * 100).toFixed(2) + "%)";
    } catch (err) {
      console.error(err);
      result.innerText = "❌ มีปัญหาในการส่งรูปไป backend";
    }
  }, "image/png");
});
